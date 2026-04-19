import pandas as pd
import numpy as np

np.random.seed(42)

n = 500

data = pd.DataFrame({
    'Age': np.random.randint(22, 60, n),
    'Experience': np.random.randint(1, 20, n),
    'Salary': np.random.randint(20000, 150000, n),
    'Department': np.random.choice(['HR', 'IT', 'Sales', 'Finance'], n),
    'Training_Hours': np.random.randint(10, 100, n),
    'Previous_Rating': np.random.randint(1, 5, n)
})

# Performance Logic
data['Performance'] = np.where(
    (data['Experience'] > 10) & (data['Training_Hours'] > 50),
    'High',
    np.where(data['Previous_Rating'] > 3, 'Medium', 'Low')
)

data.to_csv("data/employee_data.csv", index=False)

print("Dataset Created!")