# RAG and Knowledge Retrieval (Historical Design)

The project documented two retrieval use cases based on Mistral `mistral-embed`, 1024-dimensional embeddings and pgvector cosine-distance search.

## Product knowledge (Sales)

- **Ingestion:** Product text, including name, category, description and specifications, was embedded and associated with product records by SKU.
- **Retrieval:** The customer message was embedded and the documented `match_products` function returned up to five similar products with similarity scores.
- **Grounding:** Retrieved product records were used as the source of product facts in the Sales prompt. The reviewer was also intended to compare the answer against the retrieved evidence.

## Customer memory (Supervisor)

- **Storage:** A short interaction summary was embedded and stored as customer memory.
- **Retrieval:** The documented `match_customer_memory` function returned up to five similar memories for the relevant customer.
- **Isolation intent:** The documented function filtered by customer ID to prevent one customer's memory from being returned for another.
- **Usage boundary:** Memory was background context only, never an authoritative source for prices, stock, order status or billing facts.

## Reproduction status

The SQL functions and workflow exports are intentionally excluded from this repository. Function names and behavior above are retained as historical architecture documentation; they are not executable resources supplied here.
