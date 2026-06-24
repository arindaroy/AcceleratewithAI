import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
import joblib
import os

MODEL_DIR = os.path.join(os.getcwd(), "models")
os.makedirs(MODEL_DIR, exist_ok=True)


def prepare_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # try to resolve an adjusted close / close column flexibly
    price_col = None
    for candidate in ["Adj Close", "Adj_Close", "Close", "close", "adjclose", "adj_close"]:
        if candidate in df.columns:
            price_col = candidate
            break
    if price_col is None:
        # fallback: choose the last numeric column
        numeric_cols = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])]
        if not numeric_cols:
            raise KeyError("No numeric price column found in dataframe")
        price_col = numeric_cols[-1]

    df["return_1d"] = df[price_col].pct_change()
    df["ma_5"] = df[price_col].rolling(5).mean()
    df["ma_10"] = df[price_col].rolling(10).mean()
    df = df.dropna()
    df["target"] = df[price_col].pct_change().shift(-1)
    df = df.dropna()
    features = ["return_1d", "ma_5", "ma_10"]
    return df, features


def train_model(df: pd.DataFrame, model_name: str = "rf_model") -> str:
    dfp, features = prepare_features(df)
    X = dfp[features]
    y = dfp["target"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    mae = mean_absolute_error(y_test, preds)
    path = os.path.join(MODEL_DIR, f"{model_name}.joblib")
    joblib.dump(model, path)
    return path


def load_model(path: str):
    return joblib.load(path)


def predict_next_return(model, df_recent: pd.DataFrame) -> float:
    dfp, features = prepare_features(df_recent)
    X = dfp[features].iloc[-1:]
    pred = model.predict(X)[0]
    return float(pred)
