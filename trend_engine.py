import pandas as pd

def detect_revenue_trend(df):

    df["revenue"] = df["quantity"] * df["price"]
    df["date"] = pd.to_datetime(df["date"])

    daily_revenue = df.groupby("date")["revenue"].sum().reset_index()

    daily_revenue = daily_revenue.sort_values("date")

    # moving average
    daily_revenue["moving_avg"] = daily_revenue["revenue"].rolling(window=7).mean()

    # trend slope using last 14 days
    last_days = daily_revenue.tail(14)

    slope = (last_days["revenue"].iloc[-1] - last_days["revenue"].iloc[0]) / 14

    if slope > 0:
        trend = "Increasing"
    elif slope < 0:
        trend = "Decreasing"
    else:
        trend = "Stable"

    return trend, slope, daily_revenue


if __name__ == "__main__":
    df = pd.read_csv("sales_cleaned.csv")

    trend, slope, daily_revenue = detect_revenue_trend(df)

    print("\n===== REVENUE TREND ANALYSIS =====\n")
    print("Revenue Trend:", trend)
    print("Trend Slope per day:", round(slope, 2))

    print("\nLast 10 Days Revenue:\n", daily_revenue.tail(10))
