import streamlit as st
import pandas as pd
import plotly.express as px

# Load cleaned data
cleaned_data_path = r'C:\Users\Pawan Kumar\Desktop\dataanalytics\data\processed\cleaned_retail_data.csv'
customer_segments_path = r'C:\Users\Pawan Kumar\Desktop\dataanalytics\data\processed\customer_spending_segments.csv'

data = pd.read_csv(cleaned_data_path, encoding='latin1')
customers = pd.read_csv(customer_segments_path, encoding='latin1')

# Add TotalPrice column if missing
if 'TotalPrice' not in data.columns:
    data['TotalPrice'] = data['Quantity'] * data['UnitPrice']

st.title("Tata Retail Sales Dashboard")

# Key metrics
total_revenue = data['TotalPrice'].sum()
total_customers = customers['CustomerID'].nunique()
total_orders = data['InvoiceNo'].nunique()

col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue (₹)", f"{total_revenue:,.0f}")
col2.metric("Total Customers", total_customers)
col3.metric("Total Orders", total_orders)

# Monthly sales trend
data['InvoiceDate'] = pd.to_datetime(data['InvoiceDate'])
data['Month'] = data['InvoiceDate'].dt.to_period('M').astype(str)
monthly_sales = data.groupby('Month')['TotalPrice'].sum().reset_index()

fig1 = px.line(monthly_sales, x='Month', y='TotalPrice', title='Monthly Sales Trend', labels={'TotalPrice':'Revenue (₹)'})
st.plotly_chart(fig1, use_container_width=True)

# Top 10 products by revenue
top_products = data.groupby('Description')['TotalPrice'].sum().sort_values(ascending=False).head(10).reset_index()
fig2 = px.bar(top_products, x='Description', y='TotalPrice', title='Top 10 Products by Revenue',
              labels={'Description':'Product', 'TotalPrice':'Revenue (₹)'})
st.plotly_chart(fig2, use_container_width=True)

# Customer segmentation counts
seg_counts = customers['SpendingCategory'].value_counts().reset_index()
seg_counts.columns = ['Spending Category', 'Count']
fig3 = px.pie(seg_counts, names='Spending Category', values='Count', title='Customer Spending Categories')
st.plotly_chart(fig3, use_container_width=True)

# Filter by spending category
selected_category = st.selectbox("Select Customer Spending Category", customers['SpendingCategory'].unique())
selected_customers = customers[customers['SpendingCategory'] == selected_category]
st.write(f"Number of customers in {selected_category}: {len(selected_customers)}")

st.write("Sample customer data:")
st.dataframe(selected_customers.head(10))
