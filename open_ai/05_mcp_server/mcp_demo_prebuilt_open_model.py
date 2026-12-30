from agents import Agent, Runner
from agents.mcp import MCPServer, MCPServerStdio
import asyncio
import sys
sys.path.append(sys.path[0] + "/..")
from llm_config import model

async def run(mcp_server : MCPServer):
    agent = Agent(
        name="Assistant",
        instructions= "Use your tools to read favorite_songs.txt. Pass only the file name as the path, with no folder. "
                      "Call tools directly and never write a tool call as text. "
                      "After reading the file, suggest one new song in plain English.",
        mcp_servers=[mcp_server],
        model=model
    )

    message = "Look at my favorite songs. Suggest one new song that I might like?"
    response = await Runner.run(agent, message)
    print(response.final_output)

async def main():
    async with MCPServerStdio(
        name = "Filesystem Server",
        params = {
            "command":"npx",
            "args":["-y", "@modelcontextprotocol/server-filesystem@2.4.0", "sample_files"]
        },
        cache_tools_list=True #if server is not be modified use this
    ) as server :
        tool_list = await server.list_tools()
        for tool in tool_list:
            print(f"Tool Name: {tool.name}")  
       
        print("Starting server")
        await run(server)    

if __name__ == "__main__":
    asyncio.run(main())        