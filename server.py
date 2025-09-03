
import asyncio

from fastmcp import FastMCP


mcp = FastMCP("Demo 🚀")

# Define your custom tool using the @mcp.tool() decorator
@mcp.tool()
def add_numbers(num1: int, num2: int) -> int:
    """Adds two integers and returns the result."""
    return num1 + num2

@mcp.tool()
def subtract_numbers(num1: int, num2: int) -> int:
    """Adds two integers and returns the result."""
    return num1 - num2


@mcp.tool
async def stream_data():
    """Streams data incrementally."""
    yield "Starting stream...\n"
    for i in range(5):
        await asyncio.sleep(1)
        yield f"Data chunk {i + 1}\n"
    yield "Stream complete."


if __name__ == "__main__":
    mcp.run(transport="http", host="127.0.0.1", port=8000, path="/mcp")