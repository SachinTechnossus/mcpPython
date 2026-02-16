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

app.mount("/mcp", mcp.sse_app())

@app.get("/")
def root():
    return {"message": "Server is running"}
