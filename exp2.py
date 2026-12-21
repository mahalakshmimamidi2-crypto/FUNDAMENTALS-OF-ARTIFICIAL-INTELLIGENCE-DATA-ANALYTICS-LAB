
import pandas as pd
import numpy as np

# Step 1: Create a sample retail sales dataset
data = {
    'Product': ['Laptop', 'Mobile', 'Tablet', 'Laptop', 'Mobile', 'Tablet', 'Laptop'],
    'Category': ['Electronics', 'Electronics', 'Electronics',
                 'Electronics', 'Electronics', 'Electronics', 'Electronics'],
    'Quantity': [2, 3, 4, 2, 5, 3, 2],
    'Price': [50000, 20000, 15000, 50000, 20000, 15000, 50000],
    'Sales': [100000, 60000, 60000, 100000, 100000, 45000, 100000]
}

df = pd.DataFrame(data)

# Step 2: Inspect the dataset
print("Original Dataset:")
print(df)

print("\nDataset Information:")
print(df.info())

print("\nStatistical Description:")
print(df.describe())

# Step 3: Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 4: Introduce missing values and handle them
df.loc[1, 'Price'] = np.nan
df['Price'] = df['Price'].fillna(df['Price'].mean())

print("\nAfter Handling Missing Values:")
print(df)

# Step 5: Remove duplicate records
df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df)

# Step 6: Correct data types
df['Quantity'] = df['Quantity'].astype(int)
df['Price'] = df['Price'].astype(float)

print("\nData Types:")
print(df.dtypes)

# Step 7: Filter records
print("\nProducts with Sales Greater than 60000:")
print(df[df['Sales'] > 60000])

# Step 8: Sort records
print("\nDataset Sorted by Sales:")
print(df.sort_values(by='Sales', ascending=False))

# Step 9: Group and Aggregate
print("\nTotal Sales by Product:")
print(df.groupby('Product')['Sales'].sum())

print("\nAverage Sales by Product:")
print(df.groupby('Product')['Sales'].mean())

# Step 10: NumPy Vectorized Calculation
quantity = np.array([2, 3, 4, 5, 6])
price = np.array([100, 200, 150, 250, 300])

vectorized_result = quantity * price

print("\nNumPy Vectorized Calculation:")
print(vectorized_result)

# Step 11: Equivalent Python Loop
loop_result = []

for i in range(len(quantity)):
    loop_result.append(quantity[i] * price[i])

print("\nPython Loop Calculation:")
print(loop_result)

# Step 12: Compare Results
print("\nAre both results equal?")
print(np.array_equal(vectorized_result, loop_result))