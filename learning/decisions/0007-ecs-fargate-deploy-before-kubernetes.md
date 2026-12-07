---
title: "ADR-0007 – Deploy to AWS ECS on Fargate (new Phase 7) before Kubernetes"
summary: A new Phase 7, right after Evals, deploys the app to AWS ECS on Fargate with Terraform as a short-lived environment (created and destroyed each study session); Kubernetes moves to Phase 12 and stays local, with EKS optional.
tags: [adr, deployment, aws, ecs, kubernetes]
status: append-only
adr_status: accepted
date: 2026-12-07
---

# ADR-0007 – Deploy to AWS ECS on Fargate before Kubernetes

## Context
[ADR-0001](0001-project-scope-and-constraints.md) (decision 2) made the project **local-first**: everything
runs in Docker on the dev machine, and AWS is used only for Bedrock (and optionally S3), so that running
costs stay near zero. The only deploy on the roadmap was Phase 11 (Kubernetes on kind/k3d, cloud optional).

The owner wants to learn how a production deploy is designed: load balancers, several copies of the app,
autoscaling, graceful deploys, and how many users one copy can handle. Background for this decision:
[concepts/deployment-and-scaling.md](../concepts/deployment-and-scaling.md). Two facts shape it:

- In industry, many teams deploy to **AWS ECS** rather than Kubernetes, especially small and medium teams
  that run only on AWS. ECS is a real skill to practise, not a toy version of Kubernetes.
- Kubernetes has many more moving parts. Learning cloud deploys *for the first time* on it means learning
  the cloud basics and Kubernetes at the same time.

## Options considered
1. **Stay as is: local-first, Kubernetes only (local) in the last phase.** Free, but the owner never does
   a real cloud deploy, and meets cloud networking, IAM and load balancers for the first time (if at all)
   wrapped inside Kubernetes.
2. **ECS on Fargate, as a short-lived environment, in its own phase (chosen).** AWS runs the machines, and
   there is no cluster fee. It teaches the cloud basics (network, load balancer, permissions, secrets,
   deploys, autoscaling) with the fewest moving parts. It ties the project to AWS, which is acceptable
   because the project already uses Bedrock.
3. **ECS on EC2** (the same ECS, but we run and patch the virtual machines). It's cheaper per hour at steady,
   high load, but adds machine management that teaches little about the app. Left as a comparison in the concept doc.
4. **EKS (managed Kubernetes on AWS) as the first cloud deploy.** Portable, with a large ecosystem, but it charges
   for the cluster itself (about $0.10/hour, ~$73/month, before any app runs; general knowledge, to verify),
   and it means learning everything at once. It stays an optional, one-session extra in the Kubernetes phase.
5. **Serverless functions (Lambda + API Gateway).** Very cheap at low traffic, but it hides the very things
   the owner wants to learn (long-running processes, load balancers, scaling copies). It also fits badly
   with long LLM calls and long-lived MCP connections.

**Where to place the phase:** right after Phase 5 (the AWS account and Terraform are fresh), or right after
Phase 6 (Evals). The owner chose **after Phase 6**: what gets deployed is then a complete app whose agent
quality is already measured. The AWS account and Terraform from Phase 5 are still in place.

## Decision
Option 2, as a **new Phase 7 – Cloud deploy on AWS ECS (Fargate)**, right after Phase 6 (Evals).

- **Short-lived environment:** Terraform creates everything at the start of a study session, and
  `terraform destroy` removes it at the end. Nothing stays running between sessions. The Phase 5 budget
  alert must exist before the first `apply`.
- **Planned steps** (refined when the phase starts):
  1. Concept doc for ECS/Fargate. Design of the AWS network (VPC and public/private subnets, with no NAT
     Gateway, because it costs about $32/month on its own).
  2. ECR (image registry). CI pushes the image, and GitHub Actions logs in to AWS with **OIDC** (no stored
     AWS keys, because the repo is public).
  3. ECS cluster, task definition and service: one uvicorn process per task, logs in CloudWatch, secrets from
     SSM Parameter Store, and a task role allowed to call Bedrock.
  4. ALB: health checks on `/readyz`, uvicorn keep-alive longer than the ALB idle timeout, graceful shutdown
     and a short deregistration delay.
  5. A small RDS Postgres loaded with a slice of the gold data (the full data lake stays local).
  6. Rolling deploys from GitHub Actions, with automatic rollback (ECS deployment circuit breaker).
  7. Autoscaling and a load test (k6 or Locust): measure what one task can handle, then set
     `--limit-concurrency` and the scaling target from that measurement.
  8. Runbook: tear down, then check the bill.
- **The phases after it move up by one:** Observability → 8, MongoDB → 9, gRPC and services → 10,
  Learning router → 11, Kubernetes → 12.
- **Kubernetes (Phase 12)** stays local (kind/k3d) and becomes a comparison with the ECS deploy: the same ideas
  under different names. A cloud EKS deploy stays optional, as at most one short session.

## Consequences
- **Amends ADR-0001, decision 2.** AWS is no longer used *only* for Bedrock/S3: Phase 7 runs the app on
  AWS too, but only during study sessions. Day-to-day development stays local-first.
- **Cost** (general-knowledge estimate, to verify with the AWS Pricing Calculator in Phase 7):
  - while the environment is up, about **$0.10/hour** for the ALB, 2 small Fargate tasks and a small RDS
    instance, so under $1 for an afternoon;
  - if it's forgotten and left running, about **$60–80/month**, hence the teardown runbook and the budget alert.
- **Production uvicorn settings move earlier**, into step 00-04 (the Dockerfile command): one process,
  `--limit-concurrency`, keep-alive, graceful shutdown, proxy headers. The ALB needs them in Phase 7,
  and Docker Compose and Kubernetes use the same image.
- **Public repo:** Terraform state can contain sensitive values, so it is never committed (remote state or a
  git-ignored local file; decided in Phase 7). AWS account IDs and ARNs stay out of the code, as configuration.
- **Older docs use the old phase numbers.** For example, ADR-0002's "Phase 9" (service split) is now
  Phase 10. Journal entries and ADRs are append-only and are not edited: add one to any old phase number of 7 or more.
- **The order now tells a story:** the monolith is deployed on ECS (simple, one service), then split into
  services (Phase 10), then run on Kubernetes (Phase 12). That is the moment where Kubernetes starts to pay off.
