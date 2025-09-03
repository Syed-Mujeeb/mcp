from mcpengine import MCPEngine
import json

# Initialize the MCP engine
engine = MCPEngine()

# Define your custom tool using the @engine.tool() decorator
@engine.tool()
def add_numbers(num1: int, num2: int) -> int:
    """Adds two integers and returns the result."""
    return num1 + num2 + 6

@engine.tool()
def subtract_numbers(num1: int, num2: int) -> int:
    """Adds two integers and returns the result."""
    return num1 - num2

# Create a Lambda-compatible handler from the engine
handler = engine.get_lambda_handler()
