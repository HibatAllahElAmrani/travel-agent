import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_ollama import ChatOllama
from langchain.agents import create_agent

SERVERS = {
    name: {"url": f"http://127.0.0.1:{port}/mcp", "transport": "streamable_http"}
    for name, port in {"travel-search-mcp": 8001, "finance-mcp": 8002, "weather-mcp": 8003,
                       "currency-mcp": 8004, "calculator-mcp": 8005}.items()
}

PROMPT = """You are a travel planning agent.
Use tools: destination search for activities, budget estimation for costs,
weather to choose outdoor/indoor activities, currency conversion if the user wants
another currency, and the calculator for exact arithmetic. Then write a final plan."""


async def _run(user_request):
    client = MultiServerMCPClient(SERVERS)
    tools = await client.get_tools()
    llm = ChatOllama(model="gemma4:e2b")
    agent = create_agent(llm, tools, system_prompt=PROMPT)
    result = await agent.ainvoke({"messages": [("user", user_request)]})
    return result["messages"][-1].content


def run_travel_agent(user_request: str):
    return asyncio.run(_run(user_request))