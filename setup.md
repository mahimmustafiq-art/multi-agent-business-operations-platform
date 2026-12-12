# Setup Notes and Reproduction Status

## Important notice

This repository is a historical portfolio record, not a runnable deployment package.

The original workflow JSON exports and SQL implementation files have intentionally been removed from the public repository. As a result, the original system cannot be recreated or deployed from the contents of this repository alone.

## Historical technology requirements

The original project design referenced:

- n8n for workflow orchestration.
- Supabase with PostgreSQL and pgvector.
- Groq for runtime LLM requests.
- Mistral `mistral-embed` for vector embeddings.
- Stripe test mode for metered billing demonstrations.

This list documents the historical stack. It is not a set of currently configured services.

## What is not included

The repository does not provide:

- n8n workflow JSON exports.
- SQL scripts for table or function creation.
- A verified live database schema.
- API credentials or environment configuration.
- A deployable application package.
- Verified active webhook URLs.

## Reproduction status

The Markdown files describe the original architecture, data model, specialist responsibilities, retrieval approach and integration design. They are reference documentation only.

The sample product-ingestion JSON is illustrative and does not create or update any database record by itself.

To build a new implementation, the architecture and security requirements would need to be reviewed and the workflows, SQL, credentials, authorization controls and tests developed independently.

No claim is made that following this document will deploy the historical system.
