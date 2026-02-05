import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 1. LOAD DATA
# ==========================================
try:
    # Ensure this path matches your folder structure
    df = pd.read_csv('data/superstore_sales.csv', encoding='latin1')
    print("✅ Data Loaded Successfully!")
except FileNotFoundError:
    print("❌ Error: 'data/superstore_sales.csv' not found.")

# ==========================================
# 2. DATA CLEANING (CRITICAL FIX HERE)
# ==========================================
# Changed dayfirst to False and added errors='coerce' to handle US dates (MM/DD/YYYY)
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=False, errors='coerce')

# Drop rows with invalid dates
df.dropna(subset=['Order Date'], inplace=True)

# Create New Columns for Analysis
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month_name()
df['Order_Month_Year'] = df['Order Date'].dt.to_period('M').astype(str)
df['Profit_Margin'] = (df['Profit'] / df['Sales']) * 100

# ==========================================
# 3. CALCULATE CORE BUSINESS KPIs
# ==========================================
total_revenue = df['Sales'].sum()
total_profit = df['Profit'].sum()
avg_margin = df['Profit_Margin'].mean()
total_orders = df['Order ID'].nunique()

print("-" * 30)
print(f"TOTAL REVENUE: ${total_revenue:,.2f}")
print(f"TOTAL PROFIT:  ${total_profit:,.2f}")
print(f"AVG MARGIN:    {avg_margin:.2f}%")
print(f"TOTAL ORDERS:  {total_orders}")
print("-" * 30)

# ==========================================
# 4. DATA VISUALIZATION
# ==========================================
sns.set_style("whitegrid")
plt.figure(figsize=(15, 12))

# --- Chart 1: Revenue Trend Over Time ---
plt.subplot(2, 2, 1)
monthly_sales = df.groupby('Order_Month_Year')['Sales'].sum()
monthly_sales.plot(kind='line', marker='o', color='teal', linewidth=2)
plt.title('Monthly Sales Trend', fontsize=14)
plt.xticks(rotation=45)
plt.ylabel('Sales ($)')

# --- Chart 2: Revenue by Product Category ---
plt.subplot(2, 2, 2)
cat_sales = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
sns.barplot(x=cat_sales.index, y=cat_sales.values, hue=cat_sales.index, palette='viridis', legend=False)
plt.title('Revenue by Category', fontsize=14)
plt.ylabel('Sales ($)')

# --- Chart 3: Profitability by Region ---
plt.subplot(2, 2, 3)
region_profit = df.groupby('Region')['Profit'].sum().sort_values(ascending=False)
sns.barplot(x=region_profit.index, y=region_profit.values, hue=region_profit.index, palette='magma', legend=False)
plt.title('Total Profit by Region', fontsize=14)
plt.ylabel('Profit ($)')

# --- Chart 4: Top 10 High-Value Products (by Sales) ---
plt.subplot(2, 2, 4)
top_products = df.groupby('Product Name')['Sales'].sum().nlargest(10)
sns.barplot(x=top_products.values, y=top_products.index, hue=top_products.index, palette='rocket', legend=False)
plt.title('Top 10 Products by Sales', fontsize=14)
plt.xlabel('Sales ($)')

# Adjust layout and show/save
plt.tight_layout()
plt.savefig('sales_analysis_dashboard.png') 
print("✅ Dashboard image saved as 'sales_analysis_dashboard.png'")
plt.show()

# ==========================================
# 5. EXPORT CLEANED DATA
# ==========================================
df.to_csv('cleaned_sales_report.csv', index=False)
print("✅ Cleaned data saved as 'cleaned_sales_report.csv'")