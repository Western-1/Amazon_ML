import pandas as pd

# === File paths ===
INPUT_CSV = "Amazon_ML/amazon.csv" #Delete “Amazon_ML/” If the code does not run
OUTPUT_CSV = "Amazon_ML/cleaned_amazon_sales.csv" 

# === 1. Extract ===
df = pd.read_csv(INPUT_CSV)
initial_rows = df.shape[0]
print("Dataframe loaded:", df.shape)

# === 2. Transform ===

# 2.1 Handle missing values
df['rating'] = pd.to_numeric(df['rating'], errors='coerce')
rating_nan_before = df['rating'].isna().sum()
df['rating'].fillna(df['rating'].mean(), inplace=True)

df['rating_count'] = pd.to_numeric(df['rating_count'], errors='coerce')
rating_count_nan_before = df['rating_count'].isna().sum()
df['rating_count'].fillna(0, inplace=True)

rows_before_dropna = df.shape[0]
df = df.dropna(subset=['product_name'])
dropped_product_name_rows = rows_before_dropna - df.shape[0]

# 2.2 Clean numeric columns (excluding rating/rating_count — already handled)
df['discounted_price'] = (
    df['discounted_price']
    .astype(str)
    .str.replace(r'[₹,]', '', regex=True)
)
df['actual_price'] = (
    df['actual_price']
    .astype(str)
    .str.replace(r'[₹,]', '', regex=True)
)
df['discount_percentage'] = (
    df['discount_percentage']
    .astype(str)
    .str.replace('%', '', regex=False)
)

df['discounted_price'] = pd.to_numeric(df['discounted_price'], errors='coerce')
df['actual_price'] = pd.to_numeric(df['actual_price'], errors='coerce')
df['discount_percentage'] = pd.to_numeric(df['discount_percentage'], errors='coerce')

# 2.3 Remove duplicates
rows_before_dedup = df.shape[0]
df = df.drop_duplicates(subset=['product_id'])
duplicates_removed = rows_before_dedup - df.shape[0]

# 2.4 Feature engineering
df['discount_amount'] = df['actual_price'] - df['discounted_price']

def categorize_rating(x):
    if x >= 4:
        return 'High'
    elif 3 <= x < 4:
        return 'Medium'
    else:
        return 'Low'

df['rating_category'] = df['rating'].apply(categorize_rating)

# 2.5 Filtering
filtered_df = df[
    df['category'].str.contains('Computers&Accessories', case=False, na=False) &
    (df['rating_count'] > 100)
]

# 2.6 Aggregation
aggregated_df = filtered_df.groupby('category').agg({
    'rating': 'mean',
    'rating_count': 'sum'
}).reset_index()

# === 3. Load ===
df.to_csv(OUTPUT_CSV, index=False)
print(f"Cleaned data saved to {OUTPUT_CSV}")

# === 4. ETL Metrics Summary ===
print("\n--- ETL Metrics ---")
print(f"Initial rows: {initial_rows:,}")
print(f"Rows after cleaning: {df.shape[0]:,}")
print(f"Total rows removed: {initial_rows - df.shape[0]:,}")
print(f"Missing 'rating' values filled with mean: {rating_nan_before:,}")
print(f"Missing 'rating_count' values filled with 0: {rating_count_nan_before:,}")
print(f"Rows removed due to missing 'product_name': {dropped_product_name_rows:,}")
print(f"Duplicate 'product_id' entries removed: {duplicates_removed:,}")
print(f"Filtered rows (Computers&Accessories with >100 ratings): {filtered_df.shape[0]:,}")