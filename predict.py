import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

# Load data
df = pd.read_csv("data/employee_data.csv")

# Encoding
le = LabelEncoder()
df['Department'] = le.fit_transform(df['Department'])
df['Performance'] = le.fit_transform(df['Performance'])

# Features & Target
X = df.drop('Performance', axis=1)
y = df['Performance']

# Train model
model = RandomForestClassifier()
model.fit(X, y)

# -------------------------------
# USER INPUT
# -------------------------------
print("\nEnter Employee Details:\n")

age = int(input("Age: "))
experience = int(input("Experience (years): "))
salary = int(input("Salary: "))
department = input("Department (HR/IT/Sales/Finance): ")
training = int(input("Training Hours: "))
rating = int(input("Previous Rating (1-5): "))

# Encode department manually
dept_map = {'HR':0, 'IT':1, 'Sales':2, 'Finance':3}
department = dept_map.get(department, 0)

# Create input dataframe
input_data = pd.DataFrame([[age, experience, salary, department, training, rating]],
columns=X.columns)

# Prediction
prediction = model.predict(input_data)

# Decode result
perf_map = {0:'Low', 1:'Medium', 2:'High'}

print("\nPredicted Performance:", perf_map[prediction[0]])