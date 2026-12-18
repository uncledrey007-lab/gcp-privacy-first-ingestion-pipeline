# Architectural Decision Records (ADR)

**Author:** Dare Clement, O. | MarTech, Cloud & Systems Architect

## ADR-001: Serverless Cloud Run + Serverless NEG vs. Compute Engine GTM VMs
* **Decision:** Route webhook traffic through Global External ALB + Cloud Armor WAF into a scale-to-zero Cloud Run gateway (`cr-ingestion-gateway`).
* **Trade-Off:** Eliminates 24/7 idle VM charges and OS patching overhead while automatically absorbing traffic bursts from 0 to 100 instances.

## ADR-002: Inline Cloud DLP Redaction Before BigQuery Persistence
* **Decision:** Redact free-text PII via regional Cloud DLP (`europe-north1`) and SHA-256 hash customer emails inside the Cloud Run gateway before streaming rows into BigQuery.
* **Trade-Off:** Adds minimal inline API latency per request, but guarantees zero raw PII ever reaches analytical storage.
