import pandas as pd



data = pd.read_csv(r'C:\Users\Pawan Kumar\Desktop\dataanalytics\Online_Retail_Data_Set.csv', encoding='latin1')

print("Columns in the dataset:")
print(data.columns)

print(data.info())
print(data.head())
print(data.describe())
