
import pandas as pd

print("--- Pandas Introduction ---")

# 1. Creating a DataFrame
print("\n1. Creating a DataFrame from a dictionary:")
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Age': [25, 30, 35, 28, 22],
    'City': ['New York', 'London', 'Paris', 'New York', 'London'],
    'Score': [85, 92, 78, 95, 88]
}
df = pd.DataFrame(data)
print(df)

# 2. Displaying basic information
print("\n2. Basic DataFrame Info (df.info()):")
df.info()
print("\n3. Descriptive Statistics (df.describe()):")
print(df.describe())

# 3. Selecting Columns
print("\n4. Selecting a single column (Series): df['Name']")
print(df['Name'])

print("\n5. Selecting multiple columns (DataFrame): df[['Name', 'City']] ")
print(df[['Name', 'City']])

# 4. Filtering Rows
print("\n6. Filtering rows where Age > 30: df[df['Age'] > 30]")
print(df[df['Age'] > 30])

print("\n7. Filtering rows for City == 'New York': df[df['City'] == 'New York']")
print(df[df['City'] == 'New York'])

print("\n8. Combining filters (Age > 25 AND City == 'London'):")
print(df[(df['Age'] > 25) & (df['City'] == 'London')])

# 5. Adding a new column
df['IsAdult'] = df['Age'] >= 18
print("\n9. DataFrame after adding 'IsAdult' column:")
print(df)

# 6. Modifying a column
df['Score'] = df['Score'] + 5 # Add 5 to all scores
print("\n10. DataFrame after modifying 'Score' column:")
print(df)

# 7. Dropping a column
df_dropped = df.drop(columns=['IsAdult'])
print("\n11. DataFrame after dropping 'IsAdult' column (original df is unchanged unless assigned):")
print(df_dropped)
print("Original df still has 'IsAdult':")
print(df)

# 8. Sorting data
print("\n12. Sorting by Age (ascending):")
print(df.sort_values(by='Age'))

print("\n13. Sorting by Score (descending):")
print(df.sort_values(by='Score', ascending=False))
