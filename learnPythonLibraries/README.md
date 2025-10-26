# Learning Guide: Pandas, NumPy, and Faker

This guide introduces three essential Python libraries used for data generation and manipulation, which were leveraged to create all the datasets in this project.

## 1. Pandas: Data Manipulation and Analysis

Pandas is a fast, powerful, flexible, and easy-to-use open-source data analysis and manipulation tool, built on top of the Python programming language. It's excellent for working with tabular data (like CSVs).

### Key Concepts:
*   **DataFrame:** A 2-dimensional labeled data structure with columns of potentially different types. You can think of it like a spreadsheet or SQL table.
*   **Series:** A 1-dimensional labeled array capable of holding any data type.

### Basic Examples:

```python
import pandas as pd

# Create a DataFrame from a dictionary
data = {'Name': ['Alice', 'Bob', 'Charlie'],
        'Age': [25, 30, 35],
        'City': ['New York', 'London', 'Paris']}
df = pd.DataFrame(data)
print("\n--- DataFrame Creation ---")
print(df)

# Read a CSV file (e.g., one of our generated files)
# df_sales = pd.read_csv('csv_data/sales.csv')
# print("\n--- Reading CSV (first 5 rows) ---")
# print(df_sales.head())

# Select a column
print("\n--- Selecting a Column (Series) ---")
print(df['Name'])

# Filter rows
print("\n--- Filtering Rows (Age > 28) ---")
print(df[df['Age'] > 28])

# Group by and aggregate
print("\n--- Grouping by City and calculating average age ---")
print(df.groupby('City')['Age'].mean())

# Add a new column
df['IsStudent'] = [True, False, True]
print("\n--- DataFrame with new column ---")
print(df)

# Save to CSV
# df.to_csv('output.csv', index=False)
```

### Further Learning:
*   [Pandas Official Documentation](https://pandas.pydata.org/docs/)
*   "Python for Data Analysis" by Wes McKinney (creator of Pandas)

## 2. NumPy: Numerical Computing

NumPy (Numerical Python) is the fundamental package for numerical computation in Python. It provides support for large, multi-dimensional arrays and matrices, along with a large collection of high-level mathematical functions to operate on these arrays.

### Key Concepts:
*   **ndarray:** The core object in NumPy, a multi-dimensional array.

### Basic Examples:

```python
import numpy as np

# Create a NumPy array
arr = np.array([1, 2, 3, 4, 5])
print("\n--- NumPy Array Creation ---")
print(arr)

# Perform element-wise operations
print("\n--- Element-wise operations (arr * 2) ---")
print(arr * 2)

# Create a 2D array (matrix)
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print("\n--- 2D Array (Matrix) ---")
print(matrix)

# Generate random numbers
print("\n--- Generating 5 random integers between 1 and 10 ---")
print(np.random.randint(1, 10, 5))

# Generate random floats
print("\n--- Generating 3 random floats between 0 and 1 ---")
print(np.random.rand(3))

# Array of zeros or ones
print("\n--- Array of zeros (shape 2x3) ---")
print(np.zeros((2, 3)))
```

### Further Learning:
*   [NumPy Official Documentation](https://numpy.org/doc/)
*   "NumPy Cookbook" by Ivan Idris

## 3. Faker: Generating Fake Data

Faker is a Python package that generates fake data for you. Whether you need to bootstrap your database, create good-looking XML documents, fill-in your persistence to stress test it, or anonymize data from a production service, Faker is for you.

### Key Concepts:
*   **Faker object:** The main entry point to generate various types of fake data.
*   **Providers:** Collections of methods for generating specific types of data (e.g., `name`, `address`, `date_time`).

### Basic Examples:

```python
from faker import Faker

fake = Faker()

print("\n--- Faker Examples ---")
print(f"Name: {fake.name()}")
print(f"Address: {fake.address()}")
print(f"Email: {fake.email()}")
print(f"Sentence: {fake.sentence()}")
print(f"Date of Birth: {fake.date_of_birth(minimum_age=18, maximum_age=65)}")
print(f"Company: {fake.company()}")
print(f"Country: {fake.country()}")

# Generate a list of fake data
fake_emails = [fake.email() for _ in range(5)]
print("\n--- List of 5 Fake Emails ---")
print(fake_emails)
```

### Further Learning:
*   [Faker Official Documentation](https://faker.readthedocs.io/en/master/)

---

This guide provides a starting point. Feel free to experiment with these libraries and explore their extensive functionalities!
