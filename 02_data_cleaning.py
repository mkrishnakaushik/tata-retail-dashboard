import pandas as pd
import os

# Load raw data (change filename/path if needed)
data = pd.read_csv(r'C:\Users\Pawan Kumar\Desktop\dataanalytics\Online_Retail_Data_Set.csv', encoding='latin1')

# Step 1: Check missing values
print("Missing values before cleaning:")
print(data.isnull().sum())

# Step 2: Drop duplicates
data = data.drop_duplicates()

# Step 3: Fix column name from Price to UnitPrice for dropping rows with missing values
data = data.dropna(subset=['InvoiceNo', 'StockCode', 'Quantity', 'InvoiceDate', 'UnitPrice', 'CustomerID'])

# Step 4: Clean data types
data['InvoiceDate'] = pd.to_datetime(data['InvoiceDate'], errors='coerce')

# Step 5: Fix negative quantities if needed (remove returns if necessary)
data = data[data['Quantity'] > 0]

# Step 6: Reset index after cleaning
data = data.reset_index(drop=True)

# Step 7: Review cleaned data info
print("\nData info after cleaning:")
print(data.info())

# Create directory if it does not exist
output_dir = r'C:\Users\Pawan Kumar\Desktop\dataanalytics\data\processed'
if not os.path.exists(output_dir):
    os.makedirs(output_dir)
    print(f"Created folder: {output_dir}")

# Step 8: Save cleaned data to new CSV for further analysis
output_file = os.path.join(output_dir, 'cleaned_retail_data.csv')
data.to_csv(output_file, index=False)

print(f"\nCleaned data saved to '{output_file}'")
