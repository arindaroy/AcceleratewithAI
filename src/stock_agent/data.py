import duckdb
import pandas as pd
import yfinance as yf
import os

DB_PATH = os.path.join(os.getcwd(), "data", "stocks.duckdb")


def fetch_data(ticker: str, period: str = "1y") -> pd.DataFrame:
    """Fetch historical OHLCV data for a ticker using yfinance."""
    df = yf.download(ticker, period=period, progress=False)
    df = df.reset_index()
    df["Ticker"] = ticker
    return df


def ensure_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    return duckdb.connect(DB_PATH)


def store_to_duckdb(df: pd.DataFrame, table_name: str):
    con = ensure_db()
    con.execute(f"CREATE TABLE IF NOT EXISTS {table_name} AS SELECT * FROM df")
    con.register("tmp_df", df)
    con.execute(f"INSERT INTO {table_name} SELECT * FROM tmp_df")
    con.close()


def query_duckdb(sql: str) -> pd.DataFrame:
    con = ensure_db()
    df = con.execute(sql).df()
    con.close()
    return df
