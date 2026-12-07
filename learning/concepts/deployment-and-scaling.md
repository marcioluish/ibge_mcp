---
title: Deployment and scaling (uvicorn, load balancers, ECS, Kubernetes)
summary: How many users one copy of the app can serve, what really limits it, and how production deploys add capacity and stay online (one uvicorn process per container, load balancer, health checks, autoscaling); ECS vs Kubernetes and when each is chosen.
tags: [deployment, scaling, uvicorn, aws, ecs, kubernetes]
related_code: [Makefile, src/ibge_mcp/main.py, src/ibge_mcp/health/router.py]
status: living
last_verified: 2026-12-07
---

# Deployment and scaling

## What it is
Two questions every production API must answer:

1. **Capacity:** how many users and requests can the app handle at the same time?
2. **Reliability:** how does it stay online when traffic grows, a copy crashes, or a new version is deployed?

The short answer to both: **you get them mostly from how the app is deployed, not from the app itself.**
You run several identical copies behind a load balancer and add copies when traffic grows.
uvicorn needs a few settings so that it behaves well in that setup.

**An analogy used throughout this doc: the API is a restaurant.**

| Restaurant | This project |
|---|---|
| A table | A [socket](#sockets-vs-requests): one open connection from a client |
| A waiter | One uvicorn process (one event loop, one CPU core) |
| A copy of the restaurant | One container running the app (an ECS *task*, a Kubernetes *pod*) |
| The host at the door | The [load balancer](../glossary.md) (AWS ALB), which sends each guest to a copy |
| The kitchen | Everything the app waits on: Postgres, Bedrock, other services |

## Sockets vs requests
- **Idle connections are cheap.** One async process can keep tens of thousands of them open (a few KB each).
  The operating system limit on open files (`ulimit -n`) is rarely what stops you.
- **Requests being worked on are what costs.** One process does CPU work on one core, one thing at a time.
  If one request runs blocking code, *every* request in that process waits.
- **The kitchen usually runs out first.** These limits are hit long before the socket limit:

  | Hidden limit | Default | Notes |
  |---|---|---|
  | Threadpool for sync `def` endpoints | 40 threads (AnyIO) | The 41st concurrent sync request waits. Prefer `async def` with async libraries. |
  | httpx client connections | 100 | Per client instance |
  | SQLAlchemy connection pool | 5 + 10 overflow | Per process (Phase 2 onwards) |
  | Bedrock | Per-account rate limits (quotas) | Too many calls → throttling errors (Phase 5) |

**Little's law** turns this into numbers: *requests in flight = requests per second × seconds per request*.
- A data endpoint at 200 req/s × 0.05 s has 10 requests in flight: easy.
- `ask_analyst` at 20 req/s × 5 s has 100 in flight, each holding an LLM call.

So the agent, not the socket count, sets this project's capacity.

## uvicorn defaults (and why they're not production settings)
Today the only server command is `make run`, which adds `--reload` (development only: it restarts on every
file change). Defaults in the pinned **uvicorn 0.54.0** (checked in its `config.py`):

| Setting | Default | Meaning |
|---|---|---|
| `--workers` | 1 | One process: one waiter |
| `--limit-concurrency` | none | **No cap**: it keeps accepting work until something breaks |
| `--backlog` | 2048 | Connections waiting to be accepted (the kernel's `somaxconn` also caps it) |
| `--timeout-keep-alive` | 5 s | How long an idle connection stays open |

`uvicorn[standard]` also installs **uvloop** (a faster event loop) and **httptools** (a faster HTTP parser).

## How production deploys add capacity and stay online
1. **More copies, not a bigger copy (horizontal scaling).** Run **one uvicorn process per container** and
   add containers. The platform (ECS, Kubernetes) restarts crashed copies, places them on machines and
   measures each one. This is FastAPI's own recommendation for containers. `--workers N` is for plain virtual
   machines without such a platform.
2. **A load balancer at the door.** Users talk only to the load balancer, which spreads requests across healthy copies.
3. **Health checks.** The load balancer asks each copy `/readyz`, and the platform asks `/livez`
   ([health-checks.md](health-checks.md)). A copy that fails stops getting traffic or is replaced.
4. **A "we're full" sign (load shedding).** With `--limit-concurrency 200`, request 201 gets an
   immediate *503 busy* instead of making everyone slow. Turning a few people away fast beats a slow
   collapse for everyone.
5. **Polite shutdown.** On a deploy, an old copy stops getting new requests, finishes the ones it has, then exits
   (`--timeout-graceful-shutdown`, plus the platform's stop timeout and the load balancer's *deregistration delay*).
6. **Autoscaling.** A rule like "keep average CPU near 60%" (or "N requests per copy") adds and removes copies
   automatically. Run at least 2 copies, in different data centers (*availability zones*).
7. **Measure, don't guess.** Load-test one copy (k6, Locust) to find where it slows down. That number sets the
   "full" limit (4) and the autoscaling target (6).

Production uvicorn command (planned for step 00-04, the Dockerfile):

```bash
uvicorn ibge_mcp.main:create_app --factory --host 0.0.0.0 --port 8000 \
  --workers 1 \
  --limit-concurrency 200 \          # starting value; set from the load test in Phase 7
  --timeout-keep-alive 75 \          # longer than the ALB idle timeout (60 s): see Gotchas
  --timeout-graceful-shutdown 25 \
  --proxy-headers --forwarded-allow-ips '*'   # real client IP from the ALB; only safe if just the ALB can reach the app
```

## ECS vs Kubernetes
Both do the same job: run copies of a container, restart them, connect them to a load balancer and scale them.

- **ECS** (*Elastic Container Service*) is AWS's own container platform. It has fewer pieces, and AWS runs the hard parts.
  With **Fargate**, there are no machines to manage either: you ask for "2 copies, 0.25 CPU and 0.5 GB each".
  With *ECS on EC2*, you run the virtual machines yourself (cheaper at steady high load, more work).
- **Kubernetes** is open source and runs anywhere (AWS EKS, Google, Azure, a laptop with kind/k3d). It has many more
  pieces and a huge ecosystem of add-ons (Helm, operators): more power, more to learn and to operate.

| Situation | Usual choice | Why |
|---|---|---|
| Small or medium team, AWS only, a few services | **ECS on Fargate** | Less to learn and run; no cluster fee |
| Dozens of services and a dedicated platform team | **Kubernetes** | Standard tooling shared by many teams |
| Must run on several clouds or on-premises | **Kubernetes** | Portable |
| The team already knows Kubernetes | **Kubernetes** | Skills usually decide |

**The number of users is usually not the deciding factor:** both run sites with millions of users. Team size,
number of services, portability and who will operate the system decide it.

The same ideas under different names:

| Idea | AWS ECS | Kubernetes |
|---|---|---|
| Description of one copy | Task definition | Pod spec |
| One running copy | Task | Pod |
| "Keep N copies running" | Service | Deployment |
| The host at the door | ALB + target group | Ingress (or Gateway) + Service |
| Automatic copies | Service Auto Scaling | HPA (Horizontal Pod Autoscaler) |

## Why we use it here
The owner wants to learn production deploys, so the roadmap has two deploy phases
([ADR-0007](../decisions/0007-ecs-fargate-deploy-before-kubernetes.md)):

- **Phase 7 – ECS on Fargate:** a real AWS deploy, created with Terraform at the start of a study session
  and destroyed at the end.
- **Phase 12 – Kubernetes:** local (kind/k3d), as a comparison with ECS. Cloud EKS is optional.

**Cost** (general-knowledge estimate, verify with the AWS Pricing Calculator in Phase 7):

| Item | Approx. while running |
|---|---|
| ALB | ~$0.02/hour + traffic |
| 2 small Fargate tasks (0.25 CPU, 0.5 GB) | ~$0.03/hour |
| Small RDS Postgres | ~$0.02/hour |
| **Total** | **~$0.10/hour; ~$60–80/month if left running** |
| NAT Gateway (avoided by design) | ~$32/month by itself |
| EKS cluster fee (Phase 12, optional) | ~$0.10/hour by itself, before any app runs |

## How we use it (patterns in this repo)
- **Today:** nothing is configured; `make run` is a development server only.
- **00-04 (Docker):** the production uvicorn command above becomes the image's command.
- **Phase 7 (ECS):** network, ECR, ECS service, ALB, RDS, deploys, autoscaling and load test, teardown
  (step list in [ADR-0007](../decisions/0007-ecs-fargate-deploy-before-kubernetes.md#decision)).
- **Phase 12 (Kubernetes):** the same image, probes and settings, on kind/k3d.

## Gotchas
- **Random 502 errors behind an ALB.** The ALB reuses idle connections for 60 s. If uvicorn closes them sooner
  (default 5 s), the ALB sometimes sends a request on a connection uvicorn just closed. Fix:
  `--timeout-keep-alive` longer than the ALB idle timeout.
- **Blocking code inside `async def`** (e.g. `requests`, `time.sleep`, a sync DB driver) freezes every request
  in that process. Use async libraries, or a plain `def` endpoint (it runs in the 40-thread pool).
- **`--reload` in production:** slow, watches files, and is not meant for it.
- **`--forwarded-allow-ips '*'`** trusts any client's `X-Forwarded-*` headers. It's safe only if the network lets
  just the load balancer reach the app (security groups).
- **Forgetting `terraform destroy`:** the environment keeps costing money. The budget alert (Phase 5) is the safety net.
- **Terraform state** can contain secrets: never commit it (public repo).
- **Several copies and stateful connections.** MCP over streamable HTTP can keep per-session state. With
  several copies, it needs sticky sessions or a stateless mode. Check against the pinned FastMCP version in Phase 4/7.
- **Long LLM calls** hold a connection and a "full" slot for seconds. Size `--limit-concurrency` and timeouts
  with them in mind (Little's law above).

## Learn more
- FastAPI, deployment concepts and Docker: https://fastapi.tiangolo.com/deployment/
- uvicorn settings: https://www.uvicorn.org/settings/
- AWS ECS developer guide: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/
- ALB idle timeout and target groups: https://docs.aws.amazon.com/elasticloadbalancing/latest/application/
- Kubernetes concepts: https://kubernetes.io/docs/concepts/
