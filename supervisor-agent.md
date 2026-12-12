# Supervisor Agent (Historical Design)

The Supervisor was designed as the central request-routing component. Its documented entry point was `POST /webhook/supervisor`, accepting fields such as `customer_id`, `customer_name` and `message`. The external customer identifier was mapped to a Supabase customer UUID.

The workflow exports previously inspected during project work are no longer included in this repository. The endpoint and behavior below describe the historical design, not a currently available service.

## Responsibilities

| Step | Historical behavior |
|---|---|
| Classify | Groq LLM classified requests as sales, support, billing, human or unknown, with confidence and reasoning |
| Route | Sales, support and billing requests were routed to their respective specialist; human/unknown requests or confidence below 0.6 were escalated |
| Memory | Retrieved up to five similar customer memories as background context |
| Review | A second LLM call evaluated the specialist response |
| Decide | Approved, retried once with reviewer feedback, or escalated |
| Audit | Recorded request and review information in `supervisor_audit_log` |
| Meter | Documented approved-answer usage recording and Stripe meter reporting |
| Remember | Saved a short interaction summary as embedded customer memory |

## Historical response structure

The documented approved response included fields such as `status`, `response`, `intent`, `specialist`, `confidence`, `attempts`, `retried`, `needs_human`, `ticket_reference`, `critique`, `audit_log_id` and `memory_count`.

The escalation response included a status, hand-off message, reason and escalation identifier.

## Review demonstration

A historical `test_mode` option (`corrupt_first_attempt` or `corrupt_all`) was documented for adding a deliberately false discount statement to a specialist response, allowing the reviewer behavior to be demonstrated.

This describes a historical test mechanism only. The workflow implementation is not included, and this repository does not provide an endpoint on which to run the test.
