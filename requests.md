# Example Request Payloads (Reference Only)

The JSON examples below illustrate the historical request shape. They are not executable API instructions.

The project previously documented a Supervisor request with fields such as:

```json
{
  "customer_id": "cust_001",
  "customer_name": "Demo Customer",
  "message": "Do you have a wireless mouse?"
}
```

A quote request was illustrated as:

```json
{
  "customer_id": "cust_001",
  "message": "I need a quote for 5 units of Lumio Silent Wireless Mouse"
}
```

A refund request was illustrated as:

```json
{
  "customer_id": "cust_001",
  "message": "I want a refund for order ORD-1003"
}
```

A historical reviewer demonstration used:

```json
{
  "customer_id": "cust_001",
  "message": "Do you have a wireless mouse?",
  "test_mode": "corrupt_all"
}
```

The product-ingestion example is retained separately in [`sample-product-ingest.json`](sample-product-ingest.json).

## Important limitations

- `cust_001` and the order number are placeholders, not real customer records.
- The examples do not establish that an API endpoint is currently available.
- Workflow JSON exports and SQL implementation files are intentionally excluded.
- Do not send these payloads to a production service based on this documentation.
