# Self-Critique Mechanism (Historical Design)

The documented Supervisor design made a second LLM call after a specialist response. The reviewer was configured conceptually as a separate evaluation step, using temperature 0.

It received the customer message, specialist answer, system-computed data (such as a ticket reference) and verified evidence records.

## Documented checks

- Relevance to the customer's request.
- Whether the answer was sufficient.
- Whether claims were supported by available evidence.
- Whether the answer contained hallucinated information.
- Whether specialist-specific business rules were followed.

Examples of specialist rules included no invented discounts in Sales, no refund promises in Support and no invented billing values in Billing.

## Expected output

The documented reviewer output included `approved`, `confidence`, `reason`, `needs_retry`, `needs_human` and `checks`.

## Historical decision logic

| Condition | Documented decision |
|---|---|
| Approved, confidence at least 0.7, no human review needed | Approve |
| Specialist failure on first attempt | Retry |
| Rejected answer on first attempt | Retry once with reviewer feedback |
| Reviewer requests a human or its output cannot be read | Escalate |
| Still insufficient after the second attempt | Escalate |

The design allowed a maximum of two specialist attempts. Reviewer output and the decision were documented as being stored in `supervisor_audit_log.critique`.

## Historical demonstration

A documented test used `test_mode: corrupt_all` to append a deliberately false discount and free-shipping statement. The author's historical test notes report that the reviewer rejected both attempts and the case reached the escalation path.

This is historical test evidence, not a test that can currently be rerun from the files in this repository.
