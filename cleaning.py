import pandas as pd

def clean_sales_data(df):

    # remove duplicates
    df = df.drop_duplicates()

    # convert date
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # fill missing quantity with median
    df["quantity"] = df["quantity"].fillna(df["quantity"].median())

    # fill missing price with median
    df["price"] = df["price"].fillna(df["price"].median())

    # remove rows where date is missing
    df = df.dropna(subset=["date"])

    return df


if __name__ == "__main__":
    df = pd.read_csv("sales.csv")
    cleaned_df = clean_sales_data(df)

    print("Before cleaning:", len(df))
    print("After cleaning:", len(cleaned_df))

    cleaned_df.to_csv("sales_cleaned.csv", index=False)