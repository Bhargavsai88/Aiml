import pandas as pd

# Create a sample DataFrame
data = {
    'Name':   ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
    'Age':    [25, 30, 35, 28, 22],
    'Dept':   ['HR', 'IT', 'Finance', 'IT', 'HR'],
    'Salary': [50000, 70000, 90000, 65000, 48000]
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

# 1. Select a single column
print("\nSelect 'Name' column:")
print(df['Name'])

# 2. Select multiple columns
print("\nSelect 'Name' and 'Salary':")
print(df[['Name', 'Salary']])

# 3. Select rows by condition (like WHERE in SQL)
print("\nEmployees in IT department:")
print(df[df['Dept'] == 'IT'])

# 4. Select rows by index using .iloc[]
print("\nFirst 3 rows (iloc):")
print(df.iloc[0:3])

# 5. Select specific rows and columns using .loc[]
print("\nRows where Age > 25, show Name and Salary:")
print(df.loc[df['Age'] > 25, ['Name', 'Salary']])

# 6. Select using numpy.select() equivalent — pd.cut / np.select
import numpy as np
conditions = [
    df['Salary'] >= 80000,
    df['Salary'] >= 60000,
    df['Salary'] < 60000
]
choices = ['High', 'Medium', 'Low']
df['Grade'] = np.select(conditions, choices)
print("\nDataFrame with Grade column (using np.select):")
print(df)