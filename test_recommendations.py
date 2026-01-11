import pandas as pd
from kpi_engine import calculate_kpis
from trend_engine import detect_revenue_trend
from anomaly_engine import detect_anomalies
from recommendation_engine import generate_recommendations

df = pd.read_csv("sales_cleaned.csv")

kpis = calculate_kpis(df)
trend, slope, daily_revenue = detect_revenue_trend(df)
anomalies, _ = detect_anomalies(df)

recommendations = generate_recommendations(kpis, trend, slope, anomalies)

print("\n===== BUSINESS RECOMMENDATIONS =====\n")
for r in recommendations:
    print("-", r)
