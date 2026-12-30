import os

def load_config():
    org_id = os.getenv("ZOHO_DESK_ORG_ID", "").strip()
    access_token = os.getenv("ZOHO_DESK_ACCESS_TOKEN", "").strip()

    default_url = "https://" + "desk." + "zoho.com"
    api_base = os.getenv("ZOHO_DESK_API_BASE", default_url).rstrip("/")

    if not org_id or not access_token:
        raise ValueError("Please set ZOHO_DESK_ORG_ID and ZOHO_DESK_ACCESS_TOKEN in .env first.")

    return {
        "org_id": org_id,
        "access_token": access_token,
        "api_base": api_base,
        "output_csv": "resolution_by_technician.csv",
    }
