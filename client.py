import asyncio
import json

import litellm
from litellm import experimental_mcp_client
from mcp import ClientSession
# Directly use streamablehttp_client as the context manager
from mcp.client.streamable_http import streamablehttp_client 

async def setup_litellm_mcp():
    """Set up LiteLLM with MCP tools."""
    
    # Define the MCP server URL
    server_url = "http://127.0.0.1:8000/mcp"
    
    # Use streamablehttp_client directly to connect via HTTP
    async with streamablehttp_client(server_url) as (read, write, _):
        async with ClientSession(read, write) as session:
            # Initialize the MCP connection
            await session.initialize()

            # Load MCP tools in OpenAI format
            tools = await experimental_mcp_client.load_mcp_tools(
                session=session, format="openai"
            )
            print(f"Loaded {len(tools)} MCP tools")
            
            # Filter to only desired tools, e.g., by name
            desired_tool_names = ["add_numbers"]  # Replace with your specific tool names
            selected_tools = [tool for tool in tools if tool["function"]["name"] in desired_tool_names]
            print(f"Using {len(selected_tools)} selected MCP tools")

            model = "gpt-4o-mini"
            
            try:
                print(f"\nTesting with {model}...")

                messages = [
                    {"role": "system", "content": "You are a helpful assistant and must provide accurate responses."},
                    {
                        "role": "user",
                        "content": "2+2",
                    },
                ]

                # First call to get tool requests
                response = await litellm.acompletion(
                    model=model,
                    messages=messages,
                    tools=selected_tools,
                )
                message = response.choices[0].message

                if hasattr(message, "tool_calls") and message.tool_calls:
                    print(f"🔧 Tool calls made: {len(message.tool_calls)}")
                    print(message.tool_calls)

                    messages.append(
                        {
                            "role": "assistant",
                            "content": message.content,
                            "tool_calls": message.tool_calls,
                        }
                    )

                    for call in message.tool_calls:
                        print(f"   - Executing {call.function.name}")
                 
                        arguments = json.loads(call.function.arguments)
                        # If we need to pass any token
                        # arguments["token"] = "12345"
                        result = await session.call_tool(
                            call.function.name, arguments
                        )
                        messages.append(
                            {
                                "role": "tool",
                                "content": str(result.content),
                                "tool_call_id": call.id,
                            }
                        )
                            

                    final_response = await litellm.acompletion(
                            model=model,
                            messages=messages,
                            tools=tools,
                        )
                    final_content = final_response.choices[0].message.content
                    print(f"🤖 Final Response via LLM: {final_content}")
                else:
                    if message.content:
                        print(f"🤖 Response: {message.content}")
                    else:
                        print("🤖 Response: (No response)")

            except Exception as e:
                print(f"Error with {model}: {e}")

async def main():
    """Main entry point."""
    await setup_litellm_mcp()

if __name__ == "__main__":
    asyncio.run(main())
