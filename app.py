import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

# Title
st.title("Employee Performance Predictor")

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
# USER INPUT UI
# -------------------------------
st.header("Enter Employee Details")

age = st.slider("Age", 20, 60, 30)
experience = st.slider("Experience", 0, 20, 5)
salary = st.number_input("Salary", 20000, 150000, 50000)
department = st.selectbox("Department", ['HR', 'IT', 'Sales', 'Finance'])
training = st.slider("Training Hours", 10, 100, 50)
rating = st.slider("Previous Rating", 1, 5, 3)

# Encode department
dept_map = {'HR':0, 'IT':1, 'Sales':2, 'Finance':3}
department_encoded = dept_map[department]

# Predict button
if st.button("Predict Performance"):
    input_data = pd.DataFrame([[age, experience, salary, department_encoded, training, rating]],
    columns=X.columns)

    prediction = model.predict(input_data)

    perf_map = {0:'Low', 1:'Medium', 2:'High'}

    st.success(f"Predicted Performance: {perf_map[prediction[0]]}")