# System Architecture (Historical Reference)

## Overview

The project documented a multi-agent customer operations architecture using n8n, Supabase, Groq, Mistral embeddings and Stripe.

A Supervisor component was intended to coordinate three specialist agents: Sales, Support and Billing. A separate review step evaluated specialist responses before approval, retry or human escalation.

The workflow exports and SQL implementation are intentionally excluded from this repository. This document describes the historical architecture, not a currently deployable system.

## Main components

### Supervisor

The central routing component was designed to classify customer messages, select a specialist and manage the review process. It also coordinated customer memory, audit records and escalation behavior.

### Specialist agents

- **Sales:** Product retrieval, grounded product answers and eligible draft quote creation.
- **Support:** Customer order lookups, complaint handling and support-ticket creation.
- **Billing:** Read-only subscription, usage and invoice lookups through Stripe.

### Data and retrieval

Supabase PostgreSQL was documented as the primary data store. pgvector supported product and customer-memory similarity search using 1024-dimensional Mistral embeddings.

### LLM and external services

- Groq `openai/gpt-oss-20b` was documented for runtime language-model tasks.
- Mistral `mistral-embed` was documented for embeddings.
- Stripe test mode was documented for metered billing and read-only billing queries.

## Historical request flow

1. The customer submitted a request to the Supervisor.
2. The Supervisor classified the intent and determined whether it required Sales, Support, Billing or human handling.
3. The selected specialist processed the request using relevant records and retrieved context.
4. A separate review step checked relevance, factual grounding and business-rule compliance.
5. The Supervisor approved the response, retried the specialist once or escalated the request.
6. The design recorded audit information and relevant customer memory.

## Architecture diagram

![Historical multi-agent architecture](architecture.png)

Editable Mermaid source: [architecture.mermaid](architecture.mermaid).

## Security boundary

The historical design included direct specialist test webhooks as well as the Supervisor entry point. The direct test paths could bypass Supervisor review. Earlier exports also documented an unauthenticated product-ingestion endpoint.

These are historical security observations. They do not establish current endpoint availability.

See [Security and Limitations](security-and-limitations.md) for details.

## Reproduction limitation

Workflow JSON exports and SQL implementation files are not included in this repository. Component descriptions and flow details are retained as documentation, but the architecture cannot be deployed or reproduced from this repository alone.
