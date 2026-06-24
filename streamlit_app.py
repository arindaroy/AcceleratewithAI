import streamlit as st
import asyncio
import plotly.graph_objects as go
from src.stock_agent.orchestrator import Orchestrator
from src.stock_agent.supervisor import Supervisor
from src.stock_agent import data


st.title("Stock Prediction Agent")

tickers_input = st.text_input("Tickers (comma separated)", value="AAPL,MSFT,GOOG")
period = st.selectbox("Period", ["1y", "6mo", "3mo", "1mo"], index=0)

if st.button("Run Analysis"):
    tickers = [t.strip().upper() for t in tickers_input.split(",") if t.strip()]
    orchestrator = Orchestrator(tickers, period=period)

    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    results = loop.run_until_complete(orchestrator.run_all())

    supervisor = Supervisor()
    summary = supervisor.aggregate(results)

    st.subheader("Recommendations")
    st.write(summary["summary"])

    st.subheader("Top Buys")
    st.write(summary["top_buys"])

    for res in results:
        ticker = res.get("ticker")
        df = data.fetch_data(ticker, period=period)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=df["Date"], y=df["Adj Close"], name=ticker))
        st.plotly_chart(fig, use_container_width=True)
