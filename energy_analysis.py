import pandas as pd
import numpy as np

def preprocess(df):
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df['day'] = df['timestamp'].dt.day_name()
    df['hour'] = df['timestamp'].dt.hour
    return df

def forecast_usage(df):
    daily = df.groupby(df['timestamp'].dt.date)['usage_kwh'].sum()
    forecast = daily.rolling(window=2).mean().shift(-1).dropna()
    return forecast

def detect_anomalies(df):
    threshold = df['usage_kwh'].mean() + 2 * df['usage_kwh'].std()
    anomalies = df[df['usage_kwh'] > threshold]
    return anomalies

def generate_recommendations(df):
    recs = []
    forecast = forecast_usage(df)
    if not forecast.empty:
        peak_day = forecast.idxmax()
        recs.append(f"Your energy is forecasted highest on {peak_day}. Consider reducing usage early that day.")

    if df['usage_kwh'].mean() > 15:
        recs.append("Average usage is high. Consider optimizing AC and lighting during peak hours.")

    if detect_anomalies(df).shape[0] > 0:
        recs.append("Possible anomaly detected. Check for faulty or always-on appliances.")

    recs.append("Avoid heavy appliance use (like washing, AC) during peak consumption days.")
    return recs
