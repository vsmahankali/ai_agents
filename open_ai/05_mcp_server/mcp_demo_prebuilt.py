from agents import Agent, Runner
from agents.mcp import MCPServer, MCPServerStdio
import asyncio

async def run(mcp_server : MCPServer):
    agent = Agent(
        name="Assistant",
        instructions="You are a helpful assistant and would use given tools to help the user",
        mcp_servers=[mcp_server]
    )

    message = "Look at my favorite_songs. Suggest one new song that I might like?"
    response = await Runner.run(agent, message)
    print(response.final_output)

async def main():
    async with MCPServerStdio(
        name = "Filesystem Server",
        params = {
            "command":"npx",
            "args":["-y", "@modelcontextprotocol/server-filesystem", "sample_files"]
        },
        cache_tools_list=True #if server is not be modified use this
    ) as server :
        tool_list = await server.list_tools()
        for tool in tool_list:
            print(f"Tool Name: {tool.name}, Description: {tool.description}")  
       
        print("Starting server")
        await run(server)    

if __name__ == "__main__":
    asyncio.run(main())        