from agents import Agent, Runner
from agents.mcp import MCPServer, MCPServerStdio
import asyncio

async def run(file_mcp_server, time_mcp_server):
    agent = Agent(
        name="Assistant",
        instructions="You are a helpful assistant and would use given tools to help the user",
        mcp_servers=[file_mcp_server, time_mcp_server]
    )

    message = "Look at my favorite_songs. Suggest one new song that I might like?"
    print(f"\n\nRunning Message: {message}")
    response = await Runner.run(starting_agent=agent, input=message)
    print(response.final_output)

    message = " when it is 4 PM in new York, What time is it in London?"
    print(f"\n\nRunning Message: {message}")
    response = await Runner.run(starting_agent=agent, input=message)
    print(response.final_output)

async def main():
    async with MCPServerStdio(
        name = "Filesystem Server",
        params = {
            "command":"npx",
            "args":["-y", "@modelcontextprotocol/server-filesystem", "sample_files"]
        },
        cache_tools_list=True #if server is not be modified use this
    ) as file_mcp_server, MCPServerStdio (
        name = "Time Server",
        params = {
            "command":"python",
            "args":["-m", "mcp_server_time", "--local-timezone=America/New_York"]
        },
        cache_tools_list=True #if server is not be modified use this
    ) as time_mcp_server:
       
        print("Starting server")
        await run(file_mcp_server, time_mcp_server)    

if __name__ == "__main__":
    asyncio.run(main())        