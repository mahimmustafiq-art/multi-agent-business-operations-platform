# Stripe Integration (Historical Design)

The project documented a Stripe integration intended to use Stripe test mode. Credentials were described as being stored in n8n credentials rather than embedded in workflow definitions.

The relevant workflow exports and SQL implementation are intentionally not distributed in this repository. The following describes the historical integration design, not a currently connected Stripe account.

## Historical billing setup

A one-time setup workflow was documented as creating:

1. An AI Requests billing meter using the `ai_request` event and sum aggregation, mapped to customers through `stripe_customer_id`.
2. A product and metered monthly USD price of five cents per request, with lookup key `ai_request_usage_monthly`.
3. Stripe customers and subscriptions for Supabase customers without an existing Stripe ID.

The documented subscription collection method was `send_invoice`, with payment due in 30 days. Created Stripe IDs were written back to customer records. Idempotency keys were described for setup steps.

## Usage reporting design

The Supervisor design documented recording one `ai_request` usage event for each approved answer, sending a Stripe meter event identified by the usage-event ID, and marking the record as reported. Escalated answers were not counted. The notes indicated that usage could take several minutes to appear in Stripe.

## Billing lookups

The Billing specialist was documented as reading subscription information, meter usage, recent invoices and an upcoming-invoice preview. It was not designed to modify subscriptions, send invoices, apply credits or issue refunds.

No current Stripe configuration, credentials, live subscription or working integration is included or claimed by this repository.
