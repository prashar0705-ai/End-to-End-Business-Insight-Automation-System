import pandas as pd
from kpi_engine import calculate_kpis
from trend_engine import detect_revenue_trend
from anomaly_engine import detect_anomalies
from insight_generator import generate_insights
from recommendation_engine import generate_recommendations
from report_generator import generate_report

df = pd.read_csv("sales_cleaned.csv")

kpis = calculate_kpis(df)
trend, slope, _ = detect_revenue_trend(df)
anomalies, _ = detect_anomalies(df)

insights = generate_insights(kpis, trend, slope, anomalies)
recommendations = generate_recommendations(kpis, trend, slope, anomalies)

report = generate_report(kpis, insights, recommendations)

with open("executive_report.txt", "w") as f:
    f.write(report)

print("\n===== REPORT GENERATED SUCCESSFULLY =====\n")
print(report)
