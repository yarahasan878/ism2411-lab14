# Reflection

# 1. I think filling in missing values is the hardest
# decision because we don't know what the original values
# were. I would want to know why they were missing before
# deciding what to do with them.

# 2. Yes, I think my comments are easy to understand.
# I explained why I removed some values and kept others
# instead of just explaining what the code does.

# 3. I didn't expect to see negative revenue in the data.
# I learned that negative numbers are not always mistakes
# because they can represent customers returning products.


import pandas as pd

# Exercise 1: Inspect
df = pd.read_csv("data/messy_sales.csv")

df.info()
print(df.isnull().sum())


# Exercise 2
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())

# Exercise 3
print("Shape before:", df.shape)

df = df.dropna(subset=["order_id", "order_date"])


df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].mean()
)

print("Shape after:", df.shape)
print(df.isnull().sum())

# Exercise 4
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)

print("Invalid dates:", df["order_date"].isna().sum())

df["unit_price"] = df["unit_price"].str.replace(
    "$", "", regex=False
).str.replace(",", "", regex=False).astype(float)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)

print(df.dtypes)

# Exercise 5
print("Duplicates:", df.duplicated().sum())

df = df.drop_duplicates()

print("Shape after duplicates:", df.shape)

# Exercise 6
print(df.describe())

df = df[df["quantity_sold"] != 9999]

print("Shape after cleaning:", df.shape)

# Exercise 7
df.to_csv("data/clean_sales.csv", index=False)

cleaned = pd.read_csv("data/clean_sales.csv")
cleaned.info()

cleaned = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

cleaned.info()