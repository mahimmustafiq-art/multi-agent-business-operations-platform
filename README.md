# Multi-Agent AI Business Operations Platform

A historical portfolio project documenting a multi-agent customer operations system designed around n8n, Supabase, Stripe and LLMs.

The system was designed to coordinate Sales, Support and Billing specialists through a Supervisor agent. A separate review step evaluated specialist responses before approval, retry or escalation.

**Project status:** Historical portfolio documentation. Workflow JSON exports and SQL implementation files are intentionally not distributed in this repository. This repository is not a deployable or reproducible copy of the original system.

## Project overview

The documented architecture included:

- **Supervisor:** Classified incoming requests and routed them to the appropriate specialist.
- **Sales agent:** Answered product questions using retrieved catalogue information and prepared eligible draft quotes.
- **Support agent:** Looked up customer orders and documented support requests for human follow-up.
- **Billing agent:** Retrieved read-only subscription, usage and invoice information from Stripe.
- **Review mechanism:** Evaluated specialist responses for relevance, evidence and business-rule compliance.
- **Customer memory:** Used embeddings and vector retrieval to provide relevant historical context.

## Historical technology stack

| Component | Technology |
|---|---|
| Workflow orchestration | n8n |
| Database | Supabase / PostgreSQL |
| Vector search | pgvector |
| Runtime LLM | Groq, `openai/gpt-oss-20b` |
| Embeddings | Mistral, `mistral-embed` (1024 dimensions) |
| Billing integration | Stripe (documented test-mode design) |

These technologies describe the original project design. Their presence in this table does not imply currently connected services or active credentials.

## Historical architecture

The intended request flow was:

1. A customer request reached the Supervisor.
2. The Supervisor classified the intent and selected a specialist.
3. The specialist used the relevant customer, product, order or billing information.
4. A separate review step evaluated the specialist's response.
5. The Supervisor approved the response, retried once or escalated it for human review.
6. The design recorded audit information and relevant customer memory.

See the [architecture documentation](architecture.md), [Mermaid source](architecture.mermaid) and [architecture diagram](architecture.png).

## Repository contents

This repository preserves project documentation and portfolio materials:

- `architecture.md` and `architecture.mermaid` — architecture reference.
- `architecture.png` — architecture diagram.
- `database.md` — historical database design.
- `rag-architecture.md` — retrieval and vector-search design.
- `supervisor-agent.md` — Supervisor design.
- `sales-agent.md`, `support-agent.md`, `billing-agent.md` — specialist designs.
- `self-critique.md` — response review design.
- `stripe-integration.md` — historical billing integration design.
- `security-and-limitations.md` — security considerations and known limitations.
- `setup.md` — reproduction status and historical setup notes.
- `requests.md` and `sample-product-ingest.json` — illustrative request examples.
- `self-critique.md` — historical review demonstration notes.
- `Multi-Agent-AI-Portfolio-Carousel.pdf` and `slide-01.png` through `slide-07.png` — portfolio presentation materials.

## Security considerations

Earlier workflow exports inspected during project work documented five unauthenticated webhook entry points: Supervisor, Sales test, Support test, Billing test and product ingestion.

The specialist test endpoints were documented as bypassing Supervisor review. The product-ingestion endpoint was documented as capable of writing product records. These were important design risks.

The exports have since been removed from this public repository. These observations are historical security findings, not claims that any endpoint is currently deployed or accessible.

See [Security and Limitations](security-and-limitations.md).

## Evidence and limitations

Historical author notes described functional testing of the original project. Those notes are not independently reproducible from the current repository.

Important limitations included:

- No authentication layer documented for the historical webhook entry points.
- No documented refund policy or automated refund execution.
- No load or production-readiness testing evidence.
- Some specialist workflow IDs were hard-coded in the original design.
- Potential duplicate quote risk required further safeguards.
- Customer memory and usage-event behavior did not have a complete retained test record.
- No verified current deployment, live webhook, database or Stripe connection is claimed.

The repository upgrade adds documentation and offline repository validation. It does not recreate or validate the original live integrations.

## Demo

[Watch the historical project demo on YouTube](https://youtu.be/XajpSii3VII)

## Documentation

- [Architecture](architecture.md)
- [Database design](database.md)
- [RAG architecture](rag-architecture.md)
- [Supervisor agent](supervisor-agent.md)
- [Sales agent](sales-agent.md)
- [Support agent](support-agent.md)
- [Billing agent](billing-agent.md)
- [Self-critique mechanism](self-critique.md)
- [Stripe integration](stripe-integration.md)
- [Security and limitations](security-and-limitations.md)
- [Historical setup notes](setup.md)
- [Example request payloads](requests.md)

## Author

**Khalid Mostafiq Mahim**
AI Automation Specialist
GitHub: [@mahimmustafiq-art](https://github.com/mahimmustafiq-art)

---

This repository is maintained as a transparent historical portfolio record. It does not claim a current production deployment or provide the implementation files required to reproduce the original system.
