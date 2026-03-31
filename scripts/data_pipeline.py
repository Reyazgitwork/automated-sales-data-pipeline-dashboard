import pandas as pd
import glob

files = glob.glob("data/raw/*.csv")

print("Files found:", files)

df_list = []

for file in files:
    df = pd.read_csv(file)

    # Clean column names
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # Fix column name differences
    df = df.rename(columns={
        "orderid": "order_id",
        "orderdate": "order_date"
    })

    df_list.append(df)

combined_df = pd.concat(df_list, ignore_index=True)
# Remove duplicate columns
combined_df = combined_df.loc[:, ~combined_df.columns.duplicated()]

# Remove rows where order_id is missing
combined_df = combined_df.dropna(subset=["order_id"])
print("Rows before cleaning:", len(combined_df))

for col in ['region', 'product', 'category']:
    if col in combined_df.columns:
        combined_df[col] = combined_df[col].astype(str).str.strip().str.title()

combined_df['profit'] = combined_df['profit'].fillna(0)
combined_df['sales'] = combined_df['sales'].fillna(combined_df['sales'].median())

combined_df['order_date'] = pd.to_datetime(combined_df['order_date'], errors='coerce')

combined_df = combined_df.drop_duplicates()

print("Rows after cleaning:", len(combined_df))

combined_df['month'] = combined_df['order_date'].dt.month_name()
combined_df['year'] = combined_df['order_date'].dt.year

combined_df.to_csv("data/cleaned/cleaned_sales_data.csv", index=False)

print("Cleaned file saved successfully!")