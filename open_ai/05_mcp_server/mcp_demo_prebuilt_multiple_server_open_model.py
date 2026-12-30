from agents import Agent, Runner
from agents.mcp import MCPServer, MCPServerStdio
import asyncio
import sys
sys.path.append(sys.path[0] + "/..")
from llm_config import model

def show_steps(response):
    print("\n--- Steps ---")
    for item in response.new_items:
        if item.type == "tool_call_item":
            raw = item.raw_item
            print("TOOL CALL:", getattr(raw, "name", raw), getattr(raw, "arguments", ""))
        elif item.type == "tool_call_output_item":
            print("TOOL RESULT:", item.output)
        else:
            print(item.type)
    print("--- End steps ---\n")

async def run(file_mcp_server, time_mcp_server):
    agent = Agent(
        name="Assistant",
        instructions="Use your tools to read favorite_songs.txt. Pass only the file name as the path, with no folder. "
                      "Call tools directly and never write a tool call as text. "
                      "After reading the file, suggest one new song in plain English.",
        mcp_servers=[file_mcp_server, time_mcp_server],
        model=model
    )

    message = "Look at my favorite_songs. Suggest one new song that I might like?"
    print(f"\n\nRunning Message: {message}")
    response = await Runner.run(starting_agent=agent, input=message)
    #show_steps(response)          # add this line
    print(response.final_output)

    message = "when it is 4 PM in new York, What time is it in London?"
    print(f"\n\nRunning Message: {message}")
    response = await Runner.run(starting_agent=agent, input=message)
    #show_steps(response)          # add this line
    print(response.final_output)

async def main():
    async with MCPServerStdio(
        name = "Filesystem Server",
        params = {
            "command":"npx",
            "args":["-y", "@modelcontextprotocol/server-filesystem@2.4.0", "sample_files"]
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