# Security and Limitations

## Scope and status

This document records security observations from the historical project design and workflow exports inspected during development.

The workflow JSON exports and SQL implementation files are intentionally excluded from this repository. No current deployment, active endpoint, database or third-party integration is asserted.

## Historical webhook exposure

Earlier workflow exports documented five unauthenticated webhook entry points:

| Historical endpoint | Purpose |
|---|---|
| `POST /webhook/supervisor` | Main customer request entry point |
| `POST /webhook/sales-agent-test` | Direct Sales specialist test |
| `POST /webhook/support-agent-test` | Direct Support specialist test |
| `POST /webhook/billing-agent-test` | Direct Billing specialist test |
| `POST /webhook/product-ingest` | Product catalogue ingestion |

These are historical endpoint paths, not verified current URLs.

### Risks identified

- **No webhook authentication:** The historical configuration did not document an authentication mechanism for these entry points.
- **Supervisor bypass:** Direct specialist test endpoints could bypass the Supervisor's classification and review process.
- **Customer record access:** Specialist workflows accepted customer identifiers. The documented design intended customer-scoped queries, but UUID validation alone is not authentication or authorization.
- **Product ingestion:** The product-ingestion endpoint was documented as able to upsert product records without a documented caller-authentication layer.
- **Write operations:** Sales and Support designs included database writes for quotes and support tickets.

These findings describe the historical exported configuration. They do not establish whether any endpoint remains active or reachable.

## Other documented limitations

- No complete refund policy or automated refund execution was implemented in the documented design.
- Billing operations were intended to be read-only.
- Historical notes identified hard-coded specialist workflow IDs.
- Duplicate quote creation required additional safeguards.
- The system was not documented as load-tested or production-ready.
- Customer memory and usage-event behavior did not have complete retained test evidence.
- The database design was reconstructed from project documentation and workflow behavior, not exported from a verified live database.
- No complete SQL implementation is distributed in this repository.

## Credentials and customer data

The public repository should not contain API keys, passwords, access tokens, live customer records or private integration credentials.

The current repository preserves illustrative examples and documentation. Placeholder values such as `cust_001` are not real customer identifiers.

## Historical test-mode behavior

The original Supervisor design documented a `test_mode` mechanism for injecting deliberately incorrect claims into specialist responses so that the review mechanism could be demonstrated.

This is retained as historical design information only. The workflow implementation is not distributed here.

## Production requirements

A future implementation based on this architecture would require, at minimum:

1. Authentication and authorization for every external webhook.
2. Server-side customer identity verification and strict tenant isolation.
3. Input validation and rate limiting.
4. Least-privilege database credentials and reviewed row-level security policies.
5. Idempotency and duplicate-write protection.
6. Secure secrets management and audit logging.
7. Explicit human approval for sensitive billing or refund operations.
8. Integration, security and load testing before any production use.

This list is a set of recommendations, not a claim that these controls exist in the historical project.
