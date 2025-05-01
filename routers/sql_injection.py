from fastapi import APIRouter, BackgroundTasks
from fastapi.responses import FileResponse
from fastapi.responses import FileResponse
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
log_output = []
log_output = []
db_structure = {}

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
    method: str = "GET"
    injectionField: str = "email"

def log(msg: str):
    print(msg)
    log_output.append(msg)
    method: str = "GET"
    injectionField: str = "email"

def log(msg: str):
    print(msg)
    log_output.append(msg)

@router.post("/start")
async def start_scan(scan_data: StartScanRequest, background_tasks: BackgroundTasks):
    global progress, results, db_structure
    progress = 0
    results = []
    db_structure = {}
    sql_service.reset_service()
    background_tasks.add_task(run_scan, scan_data)
    background_tasks.add_task(run_scan, scan_data)
    return {"message": "Scan started"}

async def run_scan(scan_data: StartScanRequest):
    global progress, results, db_structure
    global progress, results
    target_url = scan_data.targetUrl
    timeout = scan_data.timeout
    method = scan_data.method.upper()
    injection_field = scan_data.injectionField.lower()

    if method == "POST":
        payloads = SQLInjectionScan.LOGIN_PAYLOADS
        post_results = SQLInjectionScan.scan_post_sql_injection(
            target_url, timeout, payloads, field=injection_field
        )
        results.extend(post_results)
        progress = 100
        return

    payloads = (
        SQLInjectionScan.ADVANCED_SQL_PAYLOADS
        if scan_data.databaseEnumeration
        else SQLInjectionScan.SQL_PAYLOADS
    )
    method = scan_data.method.upper()
    injection_field = scan_data.injectionField.lower()

    if method == "POST":
        payloads = SQLInjectionScan.LOGIN_PAYLOADS
        post_results = SQLInjectionScan.scan_post_sql_injection(
            target_url, timeout, payloads, field=injection_field
        )
        results.extend(post_results)
        progress = 100
        return

    payloads = (
        SQLInjectionScan.ADVANCED_SQL_PAYLOADS
        if scan_data.databaseEnumeration
        else SQLInjectionScan.SQL_PAYLOADS
    )
    total_payloads = len(payloads)

    for i, payload in enumerate(payloads):
        full_url = f"{target_url}{payload}"
        try:
            log(f"[+] Scanning: {full_url}")
            log(f"[+] Scanning: {full_url}")
            response = requests.get(full_url, timeout=timeout)

            is_vulnerable = SQLInjectionScan.scan_input_sql_injection(response.text)
            log(f"[+] Payload: {payload} - Vulnerable: {is_vulnerable}")
            log(f"[+] Payload: {payload} - Vulnerable: {is_vulnerable}")
            sql_service.store_request(payload)
            sql_service.store_response(i + 1, "Vulnerable" if is_vulnerable else "Safe")

            results.append({
                "id": i + 1,
                "parameter": f"payload_{i}",
                "method": "GET",
                "type": scan_data.enumerationLevel,
                "type": scan_data.enumerationLevel,
                "payload": payload,
                "status": response.status_code,
                "length": round(len(response.text) / 1000, 3),
                "vulnerable": is_vulnerable
            })

            # Sample structure enumeration response simulation
            if scan_data.databaseEnumeration and "information_schema.columns" in payload.lower():
                db_structure = {
                    "logins": [
                        {"column": "id", "type": "INT", "nullable": False, "key": "PRI"},
                        {"column": "username", "type": "VARCHAR(255)", "nullable": False, "key": ""},
                        {"column": "password", "type": "VARCHAR(255)", "nullable": False, "key": ""},
                        {"column": "created_at", "type": "DATETIME", "nullable": True, "key": ""},
                    ]
                }

            progress = int(((i + 1) / total_payloads) * 100)
            time.sleep(1)

        except Exception as e:
            log(f"[!] Error scanning {full_url}: {e}")
            log(f"[!] Error scanning {full_url}: {e}")
            continue

@router.get("/progress")
async def get_progress():
    return {"progress": progress}

@router.get("/results")
async def get_results():
    return {"results": results, "structure": db_structure}

@router.get("/terminal-log")
async def get_terminal_log():
    return {"log": log_output}

@router.get("/export")
async def export_results():
    filename = "sql_results.txt"
    sql_service.save_results_to_file(filename)
    return FileResponse(path=filename, filename=filename, media_type='text/plain')
    return {"results": results}

@router.get("/terminal-log")
async def get_terminal_log():
    return {"log": log_output}

@router.get("/export")
async def export_results():
    filename = "sql_results.txt"
    sql_service.save_results_to_file(filename)
    return FileResponse(path=filename, filename=filename, media_type='text/plain')
