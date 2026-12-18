import hashlib
import os
from datetime import datetime, timezone
import functions_framework
from google.cloud import bigquery, dlp_v2

PROJECT_ID = os.environ.get("PROJECT_ID", "demo-project")
REGION = os.environ.get("REGION", "europe-north1")
BQ_TABLE = os.environ.get("BQ_TABLE", f"{PROJECT_ID}.ds_revenue_attribution.fact_conversion_events")

@functions_framework.http
def ingest_conversion(request):
    payload = request.get_json(silent=True) or {}
    email = str(payload.pop("email", "")).strip().lower()
    payload.pop("ip_address", None)
    payload.pop("phone_number", None)

    dlp = dlp_v2.DlpServiceClient()
    notes = str(payload.get("notes", ""))
    if notes:
        res = dlp.deidentify_content(
            request={
                "parent": f"projects/{PROJECT_ID}/locations/{REGION}",
                "item": {"value": notes},
                "deidentify_config": {
                    "info_type_transformations": {
                        "transformations": [
                            {"primitive_transformation": {"replace_with_info_type_config": {}}}
                        ]
                    }
                },
            }
        )
        payload["notes"] = res.item.value

    payload["user_sha256"] = hashlib.sha256(email.encode("utf-8")).hexdigest() if email else None
    payload["ingested_at"] = datetime.now(timezone.utc).isoformat()

    bq = bigquery.Client(project=PROJECT_ID)
    errors = bq.insert_rows_json(BQ_TABLE, [payload])
    if errors:
        return {"status": "error", "details": errors}, 500
    return {"status": "accepted", "user_sha256": payload["user_sha256"]}, 202
