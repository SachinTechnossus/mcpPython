from fastapi import FastAPI
from mcp.server.fastmcp import FastMCP

app = FastAPI()
mcp = FastMCP("Demo")

@mcp.tool()
def add(x: int, y: int) -> int:
    return x + y

@mcp.tool()
def subtract(x: int, y: int) -> int:
    return x - y

# Mount MCP
app.mount("/mcp", mcp.sse_app())

# HTTP endpoints for browser testing
@app.get("/add")
def http_add(x: int, y: int):
    return {"result": add(x, y)}

@app.get("/subtract")
def http_subtract(x: int, y: int):
    return {"result": subtract(x, y)}

@app.get("/")
def root():
    return {"message": "Server is running"}
