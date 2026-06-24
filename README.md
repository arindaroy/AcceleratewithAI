# Stock Exchange Prediction Agent

This project provides a multi-agent Stock Prediction system with Agent, Orchestrator, and Supervisor components, a Streamlit UI, and data processing using pandas, pyarrow, and duckdb.

**Quick start**

1. Create and activate a Python virtual environment (recommended):

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the Streamlit app:

```bash
streamlit run streamlit_app.py
```

Notes:
- If you want LLM-based summaries, set `OPENAI_API_KEY` in your environment.
- This project uses `yfinance` for fetching historical data.

Files:
- `streamlit_app.py` — Streamlit UI entrypoint.
- `src/stock_agent/` — core modules: `data.py`, `predictor.py`, `agent.py`, `orchestrator.py`, `supervisor.py`.