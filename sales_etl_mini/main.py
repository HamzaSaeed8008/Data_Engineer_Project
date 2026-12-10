import pandas as pd

RAW_PATH = "sales_etl_mini/data/raw/sales_raw.csv"
CLEAN_PATH = "sales_etl_mini/data/processed/sales_clean.csv"

PRODUCT_MAP = {
    "laptop": "Laptop",
    "mouse": "Mouse",
    "keyboard": "Keyboard",
    "monitor": "Monitor",
    "headphones": "Headphones",
    "usb cable": "USB Cable",
}


def extract(path):
    """CSV padho aur table wapas do."""
    return pd.read_csv(path)


def remove_duplicates(df):
    return df.drop_duplicates()


def handle_missing(df):
    df["customer_name"] = df["customer_name"].fillna("Unknown")
    df["city"] = df["city"].fillna("Unknown")
    return df.dropna(subset=["price", "quantity"])


def remove_negatives(df):
    bad_rows = (df["quantity"] <= 0) | (df["price"] <= 0)
    return df[~bad_rows]


def fix_dates(df):
    df["order_date"] = pd.to_datetime(
        df["order_date"], format="%Y-%m-%d", errors="coerce"
    )
    return df.dropna(subset=["order_date"])


def clean_text(df):
    for col in ["customer_name", "city"]:
        df[col] = df[col].str.strip().str.title()
    df["product"] = df["product"].str.strip().str.lower().map(PRODUCT_MAP)
    return df


def fix_types(df):
    df["quantity"] = df["quantity"].astype(int)
    df["price"] = df["price"].astype(int)
    return df


def transform(df):
    df = remove_duplicates(df)
    df = handle_missing(df)
    df = remove_negatives(df)
    df = fix_dates(df)
    df = clean_text(df)
    df = fix_types(df)
    return df


def load(df, path):
    df.to_csv(path, index=False)


def main():
    df = extract(RAW_PATH)
    print(f"Extract: {len(df)} rows")
    df = transform(df)
    print(f"Transform: {len(df)} rows")
    load(df, CLEAN_PATH)
    print(f"Load: {CLEAN_PATH}")


if __name__ == "__main__":
    main()