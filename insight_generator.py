def generate_insights(kpis, trend, slope, anomalies):

    insights = []

    # Revenue insight
    if slope > 0:
        insights.append("Revenue is showing an upward trend, indicating business growth.")
    elif slope < 0:
        insights.append("Revenue is declining, which may indicate sales or market issues.")
    else:
        insights.append("Revenue is stable with no major upward or downward movement.")

    # Channel insight
    top_channel = kpis["revenue_by_channel"].idxmax()
    insights.append(f"The {top_channel} channel is generating the highest revenue.")

    # Region insight
    top_region = kpis["revenue_by_region"].idxmax()
    insights.append(f"The {top_region} region is the top performing market.")

    # Sales rep insight
    top_rep = kpis["revenue_by_sales_rep"].idxmax()
    insights.append(f"Sales representative {top_rep} is contributing the most revenue.")

    # Anomaly insight
    if anomalies.empty:
        insights.append("No major abnormal revenue behavior was detected.")
    else:
        insights.append(f"{len(anomalies)} abnormal revenue days were detected that need investigation.")

    return insights
