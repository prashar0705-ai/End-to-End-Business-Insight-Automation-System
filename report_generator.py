def generate_report(kpis, insights, recommendations):

    report = []
    report.append("===== EXECUTIVE BUSINESS REPORT =====\n")

    report.append("## Key Performance Indicators\n")
    report.append(f"Total Revenue: {round(kpis['total_revenue'],2)}")
    report.append(f"Total Orders: {kpis['total_orders']}")
    report.append(f"Total Customers: {kpis['total_customers']}")
    report.append(f"Average Order Value: {round(kpis['average_order_value'],2)}\n")

    report.append("## Revenue by Channel\n")
    report.append(str(kpis["revenue_by_channel"]) + "\n")

    report.append("## Business Insights\n")
    for i in insights:
        report.append(f"- {i}")

    report.append("\n## Business Recommendations\n")
    for r in recommendations:
        report.append(f"- {r}")

    return "\n".join(report)
