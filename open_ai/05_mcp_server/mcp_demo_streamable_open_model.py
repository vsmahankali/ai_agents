from agents import Agent , Runner, gen_trace_id, trace
from agents.mcp import MCPServer, MCPServerStreamableHttp
import asyncio
import sys
sys.path.append(sys.path[0] + "/..")
from llm_config import model

async def run (mcp_server : MCPServer):
    agent = Agent(
        name = "Assistant",
        instructions ="Use the tools to help users finding the answers.",
        mcp_servers = [mcp_server],
        model = model
        )

    # Ask a question that reads then reasons.
    message = "How is the weather in Hyderabad?"
    print(f"\n\nRunning: {message}")
    result = await Runner.run(starting_agent=agent, input=message)
    print(result.final_output)

async def main():
        async with MCPServerStreamableHttp(
            name = "Weather Server",
            params = {
                "url": "http://localhost:8000/mcp"
            },
        cache_tools_list=True,
        ) as server:
            tools_list = await server.list_tools()
            for tool in tools_list:
                print(f"Tool : ", tool.name)

            print("Starting Server")
            await run(server)   

if __name__ == "__main__":
    print("Started Running")
    asyncio.run(main())    