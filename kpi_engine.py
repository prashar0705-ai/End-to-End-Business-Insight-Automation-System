import pandas as pd

def calculate_kpis(df):

    df["revenue"] = df["quantity"] * df["price"]

    kpis = {}

    kpis["total_revenue"] = df["revenue"].sum()
    kpis["total_orders"] = df["order_id"].nunique()
    kpis["total_customers"] = df["customer_id"].nunique()
    kpis["average_order_value"] = kpis["total_revenue"] / kpis["total_orders"]

    kpis["revenue_by_region"] = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
    kpis["revenue_by_category"] = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
    kpis["revenue_by_channel"] = df.groupby("channel")["revenue"].sum().sort_values(ascending=False)
    kpis["revenue_by_sales_rep"] = df.groupby("sales_rep")["revenue"].sum().sort_values(ascending=False)

    return kpis


if __name__ == "__main__":
    df = pd.read_csv("sales_cleaned.csv")

    kpis = calculate_kpis(df)

    print("\n===== BUSINESS KPIs =====\n")

    print("Total Revenue:", round(kpis["total_revenue"], 2))
    print("Total Orders:", kpis["total_orders"])
    print("Total Customers:", kpis["total_customers"])
    print("Average Order Value:", round(kpis["average_order_value"], 2))

    print("\nRevenue by Region:\n", kpis["revenue_by_region"])
    print("\nRevenue by Category:\n", kpis["revenue_by_category"])
    print("\nRevenue by Channel:\n", kpis["revenue_by_channel"])
    print("\nRevenue by Sales Rep:\n", kpis["revenue_by_sales_rep"])