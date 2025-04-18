from typing import Any

import requests
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel

from services.HTTPClient import HTTPClient, RequestManager, ProxyServer, HttpResponse 

router = APIRouter()

# --- Pydantic model for the client request ---
class ClientRequest(BaseModel):
    url: str
    method: str = "GET"
    headers: dict = {}
    parameters: dict = {}
    payload: Any = None
    cookies: dict = {} 


@router.post("/send")
async def send_client_request(client_request: ClientRequest):
    print("Endpoint /tools-dashboard/send received client_request:")
    print(client_request.dict())
    
    req_manager = RequestManager()
    proxy_server = ProxyServer()  
    client = HTTPClient(req_manager, proxy_server)
    
    # For GET requests, use the provided query parameters.
    if client_request.method.upper() == "GET":
        data = client_request.parameters
    else:
        data = client_request.payload

    try:
        client.send_request_with_cookies(
            url=client_request.url,
            data=data,
            req_type=client_request.method,
            headers=client_request.headers,
            cookies=client_request.cookies
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    response = client.receive_response()
    print("Endpoint /tools-dashboard/send sending final response:")
    print("  Status:", response.status_code)
    print("  Headers:", response.headers)
    print("  Body:", response.body)
    
    return {
        "status": response.status_code,
        "headers": response.headers,
        "body": response.body
    }
