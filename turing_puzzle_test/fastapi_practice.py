
import asyncio
from fastapi import FastAPI, Response, HTTPResponse
from fastapi.response import JSONResponse
from pydantic import BaseModel, Field
from typing import List
import uvicorn
import time


app = FastAPI(title="dasfboard profile", version="1.00")


@app.middleware("http")
async def response_timer(request, call_next):
    asyncio.sleep(1)
    
    ALLOWED_KEYS = []
    RATE_LIMIT_STORE = []
    MAX_LIMIT = 10
    
    api_key = request.header.get("token")
    
    if not api_key or api_key not in ALLOWED_KEYS:
        return JSONResponse(
            status_code=404, content = {"detail": "missing api key"}
        )
    
    if api_key not in RATE_LIMIT_STORE:
        RATE_LIMIT_STORE[api_key] = []
    current_time = time.time()
    
    one_minute_ago = current_time - 60
    RATE_LIMIT_STORE[api_key] = [t for t in RATE_LIMIT_STORE[api_key] if t > one_minute_ago]
    
    if len(RATE_LIMIT_STORE[api_key]) > MAX_LIMIT:
        return JSONResponse(
            status_code=401, content={"detail": "not allowed"}
        )
    RATE_LIMIT_STORE.append(current_time)
    response = await call_next(request)
    return response
    

class RecentOrder(BaseModel):
    order: str
    duration: time
       
class UserProfile(BaseModel):
    username: str
    first_name: str
    last_name: str
    age: int

class SystemAlert(BaseModel):
    title: str

async def prof(usr: int):
    
    return UserProfile(
        username="johnmba", first_name="John", last_name="mba", age=25
    )

async def recent_order():
    return RecentOrder(
        order="fried rice", duraion="2:50"
    )

async def system_alert():
    return SystemAlert(title="user collection")


@app.get("/dashboard", tags=["dashboard", "user"])
async def dashboard(usr):
    
    dsb = await asyncio.gather(
        prof(usr=usr), recent_order(), system_alert(), return_exceptions=True
    )
    return dsb

class MCPContent(BaseModel):
    name: str
    
class MCPToolList(BaseModel):
    id: int
    content: MCPContent

class MCPCreate(BaseModel):
    name: str
    description: str

@app.get("/public")
async def public():
    return JSONResponse(
        status_code=201, content={"detail": "this is an open endpoint"}
    )

@app.get("tools", response_model=MCPToolList)
async def tools():
    pass

async def tool_create(payload: MCPCreate):
    pass

if __name__ == "__main__":
    uvicorn.run("main:app", port=8080, workers=4, log_level="info")
