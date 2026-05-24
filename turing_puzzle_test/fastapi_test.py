
import asyncio
import time
from typing import Any, Dict, List
from fastapi import FastAPI, Request, Response, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title="FastAPI MCP Assessment API",
    version="1.0.0",
    description="Production-ready FastAPI app featuring async processing, custom middleware, and a minimal MCP interface."
)

# ==========================================
# MIDDLEWARE: Performance and Request Tracking
# ==========================================
@app.middleware("http")
async def add_process_time_and_logging_header(request: Request, call_next):
    start_time = time.perf_counter()
    
    # Process the request downstream asynchronously
    response: Response = await call_next(request)
    
    process_time = time.perf_counter() - start_time
    
    # Inject execution metrics into response headers for client diagnostics
    response.headers["X-Process-Time-Seconds"] = f"{process_time:.4f}"
    
    # Non-blocking console logging for audit trails
    print(f"[{request.method}] {request.url.path} - Status: {response.status_code} - Duration: {process_time:.4f}s")
    
    return response


# ==========================================
# ASYNC ENDPOINTS: Mock I/O Bound Tasks
# ==========================================
@app.get("/async-task", tags=["Core System"])
async def execute_async_io_bound_task(delay: int = 2):
    """Simulates an asynchronous, non-blocking I/O operation (e.g., database fetch or network call)."""
    if delay < 0 or delay > 10:
        raise HTTPException(status_code=400, detail="Delay must be between 0 and 10 seconds.")
        
    await asyncio.sleep(delay)
    return {
        "status": "success",
        "operation": "Async I/O Sleep",
        "duration_seconds": delay
    }


# ==========================================
# MCP INTERFACE: Tool Schemas & Execution
# ==========================================

# Minimal Model Context Protocol Data Models
class ToolParameterSchema(BaseModel):
    type: str = "object"
    properties: Dict[str, Any] = Field(default_factory=dict)
    required: List[str] = Field(default_factory=list)

class MCPToolDefinition(BaseModel):
    name: str
    description: str
    inputSchema: ToolParameterSchema

class MCPToolsListResponse(BaseModel):
    tools: List[MCPToolDefinition]

class MCPCallToolRequest(BaseModel):
    name: str
    arguments: Dict[str, Any] = Field(default_factory=dict)

class MCPTextContent(BaseModel):
    type: str = "text"
    text: str

class MCPCallToolResponse(BaseModel):
    content: List[MCPTextContent]
    isError: bool = False


# In-Memory Register of AI Capabilities
AVAILABLE_TOOLS = {
    "calculate_factorial": MCPToolDefinition(
        name="calculate_factorial",
        description="Asynchronously computes the mathematical factorial of a provided integer up to 100.",
        inputSchema=ToolParameterSchema(
            properties={"n": {"type": "integer", "description": "The target integer to compute."}},
            required=["n"]
        )
    )
}

@app.get("/tools", response_model=MCPToolsListResponse, tags=["MCP Interface"])
async def list_mcp_tools():
    """MCP Protocol Endpoint: Returns all functional tools available for discovery by the LLM client."""
    return MCPToolsListResponse(tools=list(AVAILABLE_TOOLS.values()))

@app.post("/tools/call", response_model=MCPCallToolResponse, tags=["MCP Interface"])
async def call_mcp_tool(payload: MCPCallToolRequest):
    """MCP Protocol Endpoint: Executes a requested tool configuration dynamically."""
    if payload.name not in AVAILABLE_TOOLS:
        raise HTTPException(status_code=404, detail=f"Requested MCP tool '{payload.name}' is not registered.")
    
    if payload.name == "calculate_factorial":
        n = payload.arguments.get("n")
        if n is None or not isinstance(n, int):
            return MCPCallToolResponse(
                content=[MCPTextContent(text="Error: Missing or invalid integer argument 'n'.")],
                isError=True
            )
        if n < 0 or n > 100:
            return MCPCallToolResponse(
                content=[MCPTextContent(text="Error: Argument 'n' must be a safe integer between 0 and 100.")],
                isError=True
            )
            
        # Execute CPU/Math logic off the main thread or directly if lightweight
        result = 1
        for i in range(1, n + 1):
            result *= i
            
        return MCPCallToolResponse(
            content=[MCPTextContent(text=f"The factorial of {n} is {result}.")]
        )

    return HTTPException(status_code=500, detail="Tool execution logic unhandled.")
