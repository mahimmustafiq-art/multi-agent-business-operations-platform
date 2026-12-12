# Support Agent (Historical Design)

The Support specialist was designed to handle order questions, complaints, refund requests and human handoffs. It was documented as callable by the Supervisor and through a separate test webhook. The workflow export is not included in this repository.

## Historical data-access design

The documented behavior limited order lookups to the customer's own records. If a message contained an order number matching `ORD-` followed by digits, the workflow looked up that order; otherwise, it retrieved the customer's latest five orders.

## Request types

`order_status`, `complaint`, `refund_request`, `human_handoff` and `general`.

## Documented business rules

- Do not invent order status, tracking numbers, delivery dates or refund status.
- No refund policy was configured. The agent was not to approve, deny, promise or estimate refunds.
- A refund request required an order belonging to the customer; otherwise, the customer was asked for the order number.
- Complaints received an empathetic response without compensation promises and were recorded for follow-up.

## Ticket handling

The historical design created `support_tickets` records for complaints, refund requests and handoffs. Refund tickets used `pending_human_review`; other ticket types used `open`.

Before creating a ticket, the workflow was documented as checking for an existing open ticket with the same customer, type and order, reusing it to avoid duplicates. Responses included a short reference derived from the ticket ID.

This is historical design documentation, not a description of a currently deployed support service.
