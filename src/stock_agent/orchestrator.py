import asyncio
from .agent import StockAgent
from typing import List
try:
    from langchain import LLMChain
    from langchain.llms import OpenAI
except Exception:
    LLMChain = None
    OpenAI = None


class Orchestrator:
    def __init__(self, tickers: List[str], period: str = "1y"):
        self.tickers = tickers
        self.period = period

    async def _run_agent(self, ticker: str):
        agent = StockAgent(ticker, period=self.period)
        return agent.analyze()

    async def run_all(self):
        tasks = [self._run_agent(t) for t in self.tickers]
        results = await asyncio.gather(*tasks)
        return results

    def summarize_with_llm(self, results):
        if OpenAI is None:
            return None
        llm = OpenAI()
        chain = LLMChain(llm=llm, prompt="Summarize these stock recommendations: {input}")
        text = chain.run({"input": str(results)})
        return text
