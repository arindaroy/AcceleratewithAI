from . import data, predictor
import pandas as pd
import os


class StockAgent:
    def __init__(self, ticker: str, period: str = "1y"):
        self.ticker = ticker
        self.period = period

    def analyze(self) -> dict:
        df = data.fetch_data(self.ticker, period=self.period)
        if df.empty:
            return {"ticker": self.ticker, "status": "no_data"}
        model_path = predictor.train_model(df, model_name=f"{self.ticker}_rf")
        model = predictor.load_model(model_path)
        pred = predictor.predict_next_return(model, df)
        recommendation = "HOLD"
        if pred > 0.01:
            recommendation = "BUY"
        elif pred < -0.01:
            recommendation = "SELL"
        return {
            "ticker": self.ticker,
            "predicted_next_return": pred,
            "recommendation": recommendation,
            "model_path": model_path,
        }
