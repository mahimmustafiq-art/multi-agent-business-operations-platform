# Database Design (Historical Reference)

The project was designed around nine tables in Supabase `public`. Primary keys were UUIDs generated with `gen_random_uuid()`. Vector columns used pgvector `vector(1024)`.

| Table | Historical purpose |
|---|---|
| `customers` | Customer records and Stripe customer IDs |
| `products` | Product catalogue and embeddings for retrieval |
| `orders` | Customer orders accessed by Support |
| `quotes` | Draft quotes created by Sales |
| `support_tickets` | Complaints, refund requests, handoffs and billing-change requests |
| `supervisor_audit_log` | Request intent, routing, review and outcome records |
| `escalations` | Human-review queue |
| `customer_memory` | Embedded customer interaction summaries |
| `usage_events` | Usage records and Stripe reporting status |

## Important implementation limitation

The SQL implementation is intentionally not distributed in this repository. Earlier project documentation described a reconstructed schema based on workflow behavior; it was not an export of a live database. Some data types were inferred, and foreign keys, indexes and row-level security were not established by that reconstruction.

This file documents the historical data model only. It is not an executable schema or a deployment guide. The repository does not currently provide the SQL required to create these tables or database functions.
