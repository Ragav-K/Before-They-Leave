from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/processed"
REPORT = ROOT / "reports"
FIELDS = """customer_id gender senior_citizen partner dependents tenure phone_service
multiple_lines internet_service online_security online_backup device_protection
tech_support streaming_tv streaming_movies contract paperless_billing payment_method
monthly_charges total_charges churn""".split()
ADDONS = FIELDS[9:15]
