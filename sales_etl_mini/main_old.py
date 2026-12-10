import pandas as pd

# Pandas ko kehte hain: saare columns dikhao
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

# 1. Extract: ganda CSV padho
RAW_PATH = "sales_etl_mini/data/raw/sales_raw.csv"
df = pd.read_csv(RAW_PATH)

# 2. Pehli nazar
print("--- Pehli 10 rows ---")
print(df.head(10))

print("--- Size (rows, columns) ---")
print(df.shape)

print("--- Har column mein kitne khali ---")
print(df.isna().sum())

# print("--- Har rows ki duplication check krna ---")
# print(df.duplicated().sum())

# print("--- Duplicates rows show krwao ---")
# print(df[df.duplicated()])

# print("--- Duplicates rows remove kr do ---")
# df = df.drop_duplicates()

print("--- ***Professional version*** ---")
# 3. Transform: duplicate rows hatao
rows_before = len(df)
duplicates = df.duplicated().sum()
df = df.drop_duplicates()
rows_after = len(df)

print("--- Duplicate safai ---")
print(f"Pehle: {rows_before} rows")
print(f"Duplicate mile: {duplicates}")
print(f"Ab: {rows_after} rows")


print(df.shape)

# print("---Khali naam ki jagah Unknown likho---")
# print(df[df["customer_name"].isna()])
# df["customer_name"] = df["customer_name"].fillna("Unknown")
# print(df["customer_name"].isna().sum())

# print("---Khali price wali row hata do---")
# df = df.dropna(subset=["price"])
# print(df.shape)

# print("---Quantity bhi, aur city bhi---")
# df["customer_name"] = df["customer_name"].fillna("Unknown")
# df["city"] = df["city"].fillna("Unknown")
# df = df.dropna(subset=["price", "quantity"])
# print(df.isna().sum())


print("--- ***Professional version*** ---")
# 4. Transform: khali values sambhalo
rows_before = len(df)

# Text wale columns: "Unknown" bhar do
df["customer_name"] = df["customer_name"].fillna("Unknown")
df["city"] = df["city"].fillna("Unknown")

# Paise wale columns: khali row hata do
df = df.dropna(subset=["price", "quantity"])

print("--- Missing values safai ---")
print(f"Pehle: {rows_before} rows")
print(f"Ab: {len(df)} rows")
print(df.isna().sum())

# 5. Transform: negative values hatao
rows_before = len(df)

negative_mask = (df["quantity"] <= 0) | (df["price"] <= 0)
print("--- Negative rows jo hat rahi hain ---")
print(df[negative_mask])

df = df[~negative_mask]

# print(f"Pehle: {rows_before} rows")
# print(f"Ab: {len(df)} rows")

# print(df["order_date"].dtype)
# df["order_date"] = pd.to_datetime(df["order_date"], format="%Y-%m-%d", errors="coerce")
# print(df["order_date"].dtype)
# print(df[df["order_date"].isna()])
# df = df.dropna(subset=["order_date"])
# print(df.shape)

# 6. Transform: dates theek karo
rows_before = len(df)

df["order_date"] = pd.to_datetime(
    df["order_date"], format="%Y-%m-%d", errors="coerce"
)

bad_dates = df[df["order_date"].isna()]
print("--- Bad dates wali rows ---")
print(bad_dates)

df = df.dropna(subset=["order_date"])

print(f"Pehle: {rows_before} rows")
print(f"Ab: {len(df)} rows")

# print(df["city"].unique())
# df["customer_name"] = df["customer_name"].str.strip().str.title()
# print(df["customer_name"].unique())
# print(df["product"].unique())
# print("USB Cable".title())

# product_map = {
#     "laptop": "Laptop",
#     "mouse": "Mouse",
#     "keyboard": "Keyboard",
#     "monitor": "Monitor",
#     "headphones": "Headphones",
#     "usb cable": "USB Cable",
# }
# df["product"] = df["product"].str.strip().str.lower().map(product_map)
# print(df["product"].unique())
# print(df["product"].isna().sum())

# 7. Transform: text saaf karo
text_columns = ["customer_name", "city"]
for col in text_columns:
    df[col] = df[col].str.strip().str.title()

product_map = {
    "laptop": "Laptop",
    "mouse": "Mouse",
    "keyboard": "Keyboard",
    "monitor": "Monitor",
    "headphones": "Headphones",
    "usb cable": "USB Cable",
}
df["product"] = df["product"].str.strip().str.lower().map(product_map)

print("--- Text safai ---")
print("Cities:", sorted(df["city"].unique()))
print("Products:", sorted(df["product"].unique()))
print("Unknown product:", df["product"].isna().sum())

df["quantity"] = df["quantity"].astype(int)
df["price"] = df["price"].astype(int)
df.to_csv("sales_etl_mini/data/processed/sales_clean.csv", index=False)
check = pd.read_csv("sales_etl_mini/data/processed/sales_clean.csv")
print(check.shape)
print(check.isna().sum())
print(check.dtypes)