import os
import sys
import requests

SCAN_TYPES = {
    "gitleaks.json": "Gitleaks Scan",
    "njsscan.sarif": "SARIF",
    "semgrep.json": "Semgrep JSON Report",
    "retire.json": "Retire.js Scan",
    "trivy.json": "Trivy Scan",
}

if len(sys.argv) != 2:
    raise SystemExit("Usage: python upload_reports.py <report-file>")

file_name = sys.argv[1]
scan_type = SCAN_TYPES.get(os.path.basename(file_name))
if not scan_type:
    raise SystemExit(f"Unsupported report type: {file_name}")
if not os.path.isfile(file_name):
    raise SystemExit(f"Report file not found: {file_name}")

token = os.getenv("DEFECTDOJO_API_TOKEN")
if not token:
    raise SystemExit("DEFECTDOJO_API_TOKEN is not set")

url = os.getenv(
    "DEFECTDOJO_API_URL",
    "https://demo.defectdojo.org/api/v2/import-scan/",
)
engagement = os.getenv("DEFECTDOJO_ENGAGEMENT_ID", "20")

headers = {"Authorization": f"Token {token}"}
data = {
    "active": True,
    "verified": True,
    "scan_type": scan_type,
    "minimum_severity": "Low",
    "engagement": engagement,
}

with open(file_name, "rb") as report:
    response = requests.post(
        url,
        headers=headers,
        data=data,
        files={"file": report},
        timeout=60,
    )

if response.status_code == 201:
    print(f"{scan_type} imported successfully")
else:
    raise SystemExit(
        f"DefectDojo import failed ({response.status_code}): {response.text}"
    )
