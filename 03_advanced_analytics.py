import pandas as pd

# Load cleaned data (update path if necessary)
cleaned_data_path = r'C:\Users\Pawan Kumar\Desktop\dataanalytics\data\processed\cleaned_retail_data.csv'
data = pd.read_csv(cleaned_data_path, encoding='latin1')

print("Data loaded for analysis:")
print(data.info())

# Calculate total price per transaction
data['TotalPrice'] = data['Quantity'] * data['UnitPrice']
total_revenue = data['TotalPrice'].sum()
print(f"\nTotal Revenue: ₹{total_revenue:,.2f}")

# Top 10 products by revenue
top_products = data.groupby('Description')['TotalPrice'].sum().sort_values(ascending=False).head(10)
print("\nTop 10 Products by Revenue:")
print(top_products)

# Sales trend by month
data['InvoiceDate'] = pd.to_datetime(data['InvoiceDate'])
data['Month'] = data['InvoiceDate'].dt.to_period('M')
monthly_sales = data.groupby('Month')['TotalPrice'].sum().reset_index()
print("\nMonthly Sales:")
print(monthly_sales)

# Customer segmentation by total spending
customer_revenue = data.groupby('CustomerID')['TotalPrice'].sum().reset_index()
customer_revenue.columns = ['CustomerID', 'TotalSpent']

# Categorize customers by spending
bins = [0, 1000, 5000, 20000, 1000000]
labels = ['Low Spenders', 'Medium Spenders', 'High Spenders', 'Very High Spenders']
customer_revenue['SpendingCategory'] = pd.cut(customer_revenue['TotalSpent'], bins=bins, labels=labels)

print("\nCustomer Spending Categories:")
print(customer_revenue['SpendingCategory'].value_counts())

# Save the customer segmentation for reporting or dashboard
output_customer_file = r'C:\Users\Pawan Kumar\Desktop\dataanalytics\data\processed\customer_spending_segments.csv'
customer_revenue.to_csv(output_customer_file, index=False)
monthly_sales.to_csv(r'C:\Users\Pawan Kumar\Desktop\dataanalytics\data\processed\monthly_sales.csv', index=False)

print(f"\nCustomer segmentation saved to: {output_customer_file}")

print("\nAnalysis complete! Ready for visualization or dashboard building.")
