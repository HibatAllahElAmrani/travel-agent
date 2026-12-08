import sys
from mcp.server.fastmcp import FastMCP

PORTS = {"travel-search-mcp": 8001, "finance-mcp": 8002, "weather-mcp": 8003,
         "currency-mcp": 8004, "calculator-mcp": 8005}


def build(name):
    server = FastMCP(name, port=PORTS[name])

    if name == "travel-search-mcp":
        @server.tool()
        def search_destination(destination: str) -> str:
            """Find tourist attractions, landmarks and activities for a destination."""
            data = {"barcelona": "Sagrada Familia, Park Guell, Gothic Quarter, La Boqueria market, Barceloneta beach, Picasso Museum"}
            return data.get(destination.lower(), f"Main sights, museums and local food in {destination}")

    elif name == "finance-mcp":
        @server.tool()
        def estimate_budget(destination: str, days: int) -> float:
            """Estimate the total travel budget in USD for a destination and a number of days."""
            return 100 * days

    elif name == "weather-mcp":
        @server.tool()
        def get_weather(city: str) -> str:
            """Get typical weather for a city, to choose outdoor or indoor activities."""
            return f"Typical weather in {city}: sunny, 24C, small chance of rain."

    elif name == "currency-mcp":
        @server.tool()
        def convert_currency(amount: float, to_currency: str) -> str:
            """Convert an amount in USD to another currency (EUR, GBP, MAD, JPY)."""
            rates = {"EUR": 0.92, "GBP": 0.79, "MAD": 10.0, "JPY": 150.0}
            r = rates.get(to_currency.upper())
            return f"{amount * r:.2f} {to_currency.upper()}" if r else "Unsupported currency"

    elif name == "calculator-mcp":
        @server.tool()
        def calculate(expression: str) -> str:
            """Compute an exact arithmetic expression such as '5*120+340'."""
            if not all(c in "0123456789+-*/(). " for c in expression):
                return "Invalid expression"
            return str(eval(expression, {"__builtins__": {}}))

    return server


if __name__ == "__main__":
    build(sys.argv[1]).run(transport="streamable-http")