import pandas as pd

def detect_anomalies(df):

    df["revenue"] = df["quantity"] * df["price"]
    df["date"] = pd.to_datetime(df["date"])

    daily_revenue = df.groupby("date")["revenue"].sum().reset_index()
    daily_revenue = daily_revenue.sort_values("date")

    mean = daily_revenue["revenue"].mean()
    std = daily_revenue["revenue"].std()

    # Z-score
    daily_revenue["z_score"] = (daily_revenue["revenue"] - mean) / std

    # Anomaly threshold
    anomalies = daily_revenue[abs(daily_revenue["z_score"]) > 2]

    return anomalies, daily_revenue


if __name__ == "__main__":
    df = pd.read_csv("sales_cleaned.csv")

    anomalies, daily_revenue = detect_anomalies(df)

    print("\n===== ANOMALY DETECTION =====\n")

    if anomalies.empty:
        print("No major anomalies detected.")
    else:
        print("Anomalies found:\n")
        print(anomalies[["date", "revenue", "z_score"]])
