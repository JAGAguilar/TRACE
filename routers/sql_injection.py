from fastapi import APIRouter, BackgroundTasks
from pydantic import BaseModel
from typing import List
from services.SQLInjection import SQLInjection
from services.SQLInjectionScan import SQLInjectionScan
import time

router = APIRouter()

sql_service = SQLInjection()
progress = 0
results = []

class StartScanRequest(BaseModel):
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

    background_tasks.add_task(run_scan_simulation)
    return {"message": "Scan started"}

async def run_scan_simulation():
    global progress, results
    fake_payloads = sql_service.get_predefined_queries()
    
    for i, payload in enumerate(fake_payloads):
        sql_service.store_request(payload)
        is_vulnerable = SQLInjectionScan.scan_input_sql_injection(payload)
        sql_service.store_response(i+1, "Vulnerable" if is_vulnerable else "Safe")
        
        results.append({
            "id": i + 1,
            "parameter": f"param_{i}",
            "method": "GET",
            "type": "1 W",
            "payload": payload,
            "status": 200,
            "length": 0.5 + i * 0.01,
            "vulnerable": is_vulnerable
        })
        
        progress = int(((i + 1) / len(fake_payloads)) * 100)
        time.sleep(2)  # simulate scanning delay

@router.get("/progress")
async def get_progress():
    return {"progress": progress}

@router.get("/results")
async def get_results():
    return {"results": results}
