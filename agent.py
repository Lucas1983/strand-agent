from strands import Agent
from strands.models.ollama import OllamaModel
from strands.tools.mcp import MCPClient
from mcp import stdio_client, StdioServerParameters

model = OllamaModel(
    model_id="mistral",
    host="http://localhost:11434")

mcp_client = MCPClient(lambda: stdio_client(
    StdioServerParameters(
        command="uvx",
        args=["awslabs.aws-documentation-mcp-server@latest"]
    )
))

agent = Agent(
    name="MyAgent",
    model=model)

response = agent("What is AWS Lambda?")
print(response)