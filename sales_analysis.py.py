import pandas as pd

# 1. LOAD DATA
# Read the CSV file into a pandas DataFrame (table)
try:
    df = pd.read_csv('sales_data.csv')
    print("✅ Dataset loaded successfully!\n")
except FileNotFoundError:
    print("❌ Error: 'sales_data.csv' not found. Make sure it is in the same folder.")
    exit()

# 2. EXPLORE DATA
print("--- DATASET OVERVIEW ---")
print(f"Total Rows & Columns: {df.shape}")
print(f"Columns: {list(df.columns)}\n")

# 3. CLEAN DATA
# Remove exact duplicate rows
df = df.drop_duplicates()

# Check for missing values and handle them safely
# Fill missing text columns with 'Unknown' and missing numbers with 0
for col in df.columns:
    if df[col].dtype == 'object':
        df[col] = df[col].fillna('Unknown')
    else:
        df[col] = df[col].fillna(0)

# Note: Inspect your CSV column names if they differ slightly from below.
# Common columns in sales_data.csv: Product, Quantity, Price, Total_Sales
# If Total_Sales column doesn't exist, calculate it from Quantity * Price:
if 'Total_Sales' not in df.columns and {'Quantity', 'Price'}.issubset(df.columns):
    df['Total_Sales'] = df['Quantity'] * df['Price']

# 4. ANALYZE SALES (3+ Key Metrics)
total_revenue = df['Total_Sales'].sum()
average_sale = df['Total_Sales'].mean()
highest_sale = df['Total_Sales'].max()
total_orders = len(df)

# Find best-selling product by total revenue (assumes a 'Product' column exists)
if 'Product' in df.columns:
    product_sales = df.groupby('Product')['Total_Sales'].sum()
    best_product = product_sales.idxmax()
    best_product_revenue = product_sales.max()
else:
    best_product = "N/A"
    best_product_revenue = 0

# 5. PRINT FORMATTED REPORT
print("=" * 40)
print("📊 SALES DATA ANALYSIS REPORT")
print("=" * 40)
print(f"Total Orders Processed : {total_orders}")
print(f"Total Revenue          : ₹{total_revenue:,.2f}")
print(f"Average Order Value    : ₹{average_sale:,.2f}")
print(f"Highest Single Sale    : ₹{highest_sale:,.2f}")
print(f"Best-Selling Product   : {best_product} (₹{best_product_revenue:,.2f})")
print("=" * 40)