from agents import Agent, Runner
from agents.mcp import MCPServer, MCPServerStdio
import asyncio
import sys
sys.path.append(sys.path[0] + "/..")
from llm_config import model

async def run(mcp_server : MCPServer):
    agent = Agent(
        name="Assistant",
        instructions="You are a helpful assistant and would use given tools to help the user",
        mcp_servers=[mcp_server],
        model = model
    )

    message = "What's the weather in London?"
    response = await Runner.run(agent, message)
    print(response.final_output)

async def main():
    async with MCPServerStdio(
        name = "Weather Server",
        params = {
            "command":"mcp",
            "args":["run","server.py"]
        },
        cache_tools_list = True
    ) as server :
        tool_list = await server.list_tools()
        for tool in tool_list:
            print(f"Tool Name: {tool.name}")  

        print("Starting server")
        await run(server)    

if __name__ == "__main__":
    asyncio.run(main())  