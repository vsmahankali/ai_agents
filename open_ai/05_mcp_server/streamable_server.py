from mcp.server.mcpserver import MCPServer
import requests

#creat instance
mcp = MCPServer("Weather Server")

@mcp.tool()
def get_weather(city: str)-> str:
    """ Get weather information for a given city """
    endpoint = "https://wttr.in"
    response = requests.get(f"{endpoint}/{city}")
    return response.text

@mcp.tool()
def add_number(a: int, b:int)-> int:
    return a + b

#run the server
if __name__ == "__main__":
    mcp.run(transport="streamable-http")