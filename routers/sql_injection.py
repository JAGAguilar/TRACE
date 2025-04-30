from fastapi import APIRouter, BackgroundTasks
from pydantic import BaseModel
from typing import List
from services.SQLInjection import SQLInjection
from services.SQLInjectionScan import SQLInjectionScan
import time
import requests

router = APIRouter()

sql_service = SQLInjection()
progress = 0
results = []

class StartScanRequest(BaseModel):
    projectId: str
    targetUrl: str
    port: str
    username: str
    password: str
    enumerationLevel: str
    timeout: int
    additionalParams: str
    databaseEnumeration: bool

@router.post("/start")
async def start_scan(scan_data: StartScanRequest, background_tasks: BackgroundTasks):
    global progress, results
    progress = 0
    results = []
    sql_service.reset_service()

    await run_scan(scan_data)  # ✅ call your real scanning function immediately
    return {"message": "Scan started"}

async def run_scan(scan_data: StartScanRequest):
    global progress, results

    target_url = scan_data.targetUrl
    timeout = scan_data.timeout
    payloads = SQLInjectionScan.ADVANCED_SQL_PAYLOADS if scan_data.databaseEnumeration else SQLInjectionScan.SQL_PAYLOADS

    total_payloads = len(payloads)

    for i, payload in enumerate(payloads):
        full_url = f"{target_url}{payload}"  # target URL plus payload
        try:
            response = requests.get(full_url, timeout=timeout)

            is_vulnerable = SQLInjectionScan.scan_input_sql_injection(response.text)

            sql_service.store_request(payload)
            sql_service.store_response(i + 1, "Vulnerable" if is_vulnerable else "Safe")

            results.append({
                "id": i + 1,
                "parameter": f"payload_{i}",
                "method": "GET",
                "type": "1 W",
                "payload": payload,
                "status": response.status_code,
                "length": round(len(response.text) / 1000, 3),
                "vulnerable": is_vulnerable
            })

            progress = int(((i + 1) / total_payloads) * 100)
            time.sleep(1)

        except Exception as e:
            print(f"Error scanning {full_url}: {e}")
            continue

@router.get("/progress")
async def get_progress():
    return {"progress": progress}

@router.get("/results")
async def get_results():
    return {"results": results}
