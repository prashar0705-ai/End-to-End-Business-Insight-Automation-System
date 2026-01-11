import pandas as pd
from kpi_engine import calculate_kpis
from trend_engine import detect_revenue_trend
from anomaly_engine import detect_anomalies
from insight_generator import generate_insights

df = pd.read_csv("sales_cleaned.csv")

kpis = calculate_kpis(df)
trend, slope, daily_revenue = detect_revenue_trend(df)
anomalies, _ = detect_anomalies(df)

insights = generate_insights(kpis, trend, slope, anomalies)

print("\n===== BUSINESS INSIGHTS =====\n")
for i in insights:
    print("-", i)
