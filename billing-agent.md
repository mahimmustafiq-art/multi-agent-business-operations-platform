# Billing Agent (Historical Design)

The Billing specialist was designed for read-only billing queries using Stripe. It was documented as callable by the Supervisor and through a separate test webhook. The workflow export is not included in this repository.

## Historical data access

The documented design required a `stripe_customer_id` on the customer record. Without one, the agent was to decline to disclose billing information.

For a mapped customer, the design described reading:

- Subscription status, plan, unit price, billing period and cancel-at-period-end status.
- The `ai_request` meter and current-period usage summary.
- The five most recent invoices.
- An upcoming-invoice preview.

Stripe objects were to be checked against the same customer before their data was used. Unavailable values were represented as `NOT AVAILABLE`.

## Request types

`usage_lookup`, `invoice_lookup`, `subscription_lookup`, `subscription_change`, `invoice_request`, `human_handoff` and `general`.

## Documented business rules

- Do not invent usage, amounts, invoice numbers, statuses or other billing facts.
- Quote numeric values exactly as returned by Stripe.
- Do not change subscriptions, cancel plans, send invoices, apply credits or issue refunds.
- Requests requiring billing changes were to be recorded for human review.

This describes the historical design only. No live Stripe connection or currently operating billing workflow is asserted.
