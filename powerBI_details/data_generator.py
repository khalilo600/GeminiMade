import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set seed for reproducibility
np.random.seed(42)

# Number of rows
num_rows = 10000

# Generate data
data = {}

# TransactionID
data['TransactionID'] = np.arange(1, num_rows + 1)

# Date
start_date = datetime(2022, 1, 1)
dates = [start_date + timedelta(days=np.random.randint(0, 730)) for _ in range(num_rows)] # 2 years of data
data['Date'] = dates

# Industry
industries = ['Retail', 'Healthcare', 'Finance', 'Manufacturing', 'Technology', 'Education', 'Hospitality']
data['Industry'] = np.random.choice(industries, num_rows, p=[0.2, 0.15, 0.15, 0.1, 0.2, 0.1, 0.1])

# ProductCategory based on Industry
product_categories = {
    'Retail': ['Electronics', 'Apparel', 'Home Goods', 'Groceries', 'Books'],
    'Healthcare': ['Medical Supplies', 'Pharmaceuticals', 'Services', 'Equipment'],
    'Finance': ['Investment Products', 'Loans', 'Insurance', 'Advisory'],
    'Manufacturing': ['Raw Materials', 'Components', 'Finished Goods', 'Machinery'],
    'Technology': ['Software', 'Hardware', 'Cloud Services', 'Consulting'],
    'Education': ['Courses', 'Books', 'Software Licenses', 'Consulting'],
    'Hospitality': ['Accommodation', 'Food & Beverage', 'Events', 'Travel Packages']
}
data['ProductCategory'] = [np.random.choice(product_categories[industry]) for industry in data['Industry']]

# ProductName (simplified for diversity)
product_names_general = ['Item A', 'Item B', 'Service X', 'Product Y', 'Solution Z', 'Module 1', 'Kit 2']
data['ProductName'] = np.random.choice(product_names_general, num_rows)

# Quantity
data['Quantity'] = np.random.randint(1, 20, num_rows)

# UnitPrice
data['UnitPrice'] = np.round(np.random.uniform(5, 500, num_rows), 2)

# Revenue (calculated later)
# Cost
data['Cost'] = np.round(data['UnitPrice'] * np.random.uniform(0.4, 0.8, num_rows), 2) # Cost is 40-80% of UnitPrice

# Region
regions = ['North', 'South', 'East', 'West', 'Central']
data['Region'] = np.random.choice(regions, num_rows, p=[0.2, 0.2, 0.2, 0.2, 0.2])

# CustomerSegment
customer_segments = ['New', 'Existing', 'Premium', 'Loyalty']
data['CustomerSegment'] = np.random.choice(customer_segments, num_rows, p=[0.25, 0.4, 0.2, 0.15])

df = pd.DataFrame(data)

# Calculate Revenue and Profit
df['Revenue'] = np.round(df['Quantity'] * df['UnitPrice'], 2)
df['Profit'] = np.round(df['Revenue'] - (df['Quantity'] * df['Cost']), 2)

# Save to CSV
output_file = 'large_scale_data.csv'
df.to_csv(output_file, index=False)

print(f"Generated {num_rows} rows of data and saved to {output_file}")