def generate_recommendations(kpis, trend, slope, anomalies):

    recommendations = []

    # Revenue trend logic
    if slope < 0:
        recommendations.append("Investigate marketing and sales strategies to reverse revenue decline.")
    elif slope > 0:
        recommendations.append("Maintain current growth strategies and consider scaling successful channels.")
    else:
        recommendations.append("Experiment with new campaigns to stimulate growth.")

    # Channel optimization
    top_channel = kpis["revenue_by_channel"].idxmax()
    recommendations.append(f"Increase investment in the {top_channel} channel as it generates the highest revenue.")

    # Region focus
    top_region = kpis["revenue_by_region"].idxmax()
    recommendations.append(f"Expand operations and marketing focus in the {top_region} region.")

    # Sales rep performance
    top_rep = kpis["revenue_by_sales_rep"].idxmax()
    recommendations.append(f"Analyze sales strategies used by {top_rep} and replicate across the team.")

    # Anomaly handling
    if not anomalies.empty:
        recommendations.append("Investigate abnormal revenue days to prevent potential business risks.")

    return recommendations
