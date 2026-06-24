import asyncio
import json
from src.stock_agent.orchestrator import Orchestrator

async def run():
    tickers = ["AAPL", "MSFT", "GOOG"]
    orchestrator = Orchestrator(tickers, period="1mo")
    results = await orchestrator.run_all()
    summary = {"count": len(results), "results": results}
    with open("test_results.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print("Wrote test_results.json")

if __name__ == "__main__":
    asyncio.run(run())
