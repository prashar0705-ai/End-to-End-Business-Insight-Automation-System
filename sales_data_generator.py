import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

orders = []
start_date = datetime(2023, 1, 1)

products = [
    ("Laptop", "Electronics", 1200),
    ("Phone", "Electronics", 800),
    ("Headphones", "Electronics", 150),
    ("Chair", "Furniture", 180),
    ("Table", "Furniture", 350),
    ("Notebook", "Stationery", 10),
    ("Pen", "Stationery", 3),
    ("Monitor", "Electronics", 300),
    ("Keyboard", "Electronics", 80),
    ("Mouse", "Electronics", 40),
]

regions = ["US", "UK", "Germany", "Canada", "India"]
channels = ["Online", "Offline", "Partner"]
sales_reps = ["John", "Emma", "Liam", "Sophia", "Noah", "Olivia"]

for i in range(1, 1201):  # 1200 orders
    order_id = 1000 + i
    date = start_date + timedelta(days=random.randint(0, 550))

    product, category, base_price = random.choice(products)
    quantity = random.randint(1, 5)

    price = base_price + random.randint(-20, 20)

    region = random.choice(regions)
    channel = random.choice(channels)
    sales_rep = random.choice(sales_reps)

    customer_id = f"C{random.randint(1, 400):03d}"

    # introduce some dirty data
    if random.random() < 0.02:
        price = None
    if random.random() < 0.02:
        quantity = None

    orders.append([
        order_id,
        date.strftime("%Y-%m-%d"),
        customer_id,
        product,
        category,
        quantity,
        price,
        region,
        sales_rep,
        channel
    ])

columns = [
    "order_id",
    "date",
    "customer_id",
    "product",
    "category",
    "quantity",
    "price",
    "region",
    "sales_rep",
    "channel"
]

df = pd.DataFrame(orders, columns=columns)

df.to_csv("sales.csv", index=False)

print("sales.csv generated successfully!")