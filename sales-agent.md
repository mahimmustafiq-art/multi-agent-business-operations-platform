# Sales Agent (Historical Design)

The Sales specialist was designed to handle product questions and draft quote requests. It was documented as callable by the Supervisor and through a separate test webhook. The workflow export is not included in this repository.

## Historical flow

1. Validate the incoming message and customer UUID.
2. Embed the message using Mistral and retrieve up to five matching products through `match_products`.
3. If no suitable products are found, return an answer indicating that verified information is insufficient.
4. Build the LLM prompt using retrieved product data only. Missing values are represented as `NOT AVAILABLE`.
5. Request structured output containing a response, confidence, used SKUs and any quote request.
6. Validate returned SKUs against the retrieved product records.

## Documented business rules

- Do not invent products, prices, availability, discounts, specifications or quote values.
- No discount data was documented; discounts should therefore not be mentioned.
- Customer memory is background context, not a source of product facts.

## Quote calculation

The documented design has the model return SKU and quantity, while code calculates line totals from product price and quantity.

A draft quote was only to be saved when every line had a price and currency, the product was in stock, quantity was between 1 and 1000, and currencies were consistent. Otherwise, the response explained why a quote could not be created and confidence was capped at 0.5.

These details describe the historical design. The workflow and SQL implementation are not distributed here, so the behavior cannot be reproduced from this repository alone.
