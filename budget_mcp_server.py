from mcp.server.fastmcp import FastMCP


server = FastMCP("budget-tools")

@server.tool()
def estimate_budget(destination: str, days: int) -> float:
  """Estimate the total travel budget in USD for a destination and a number of days."""
  base_cost = 100
  return base_cost * days

if __name__ == "__main__":
  server.run(transport="streamable-http")
