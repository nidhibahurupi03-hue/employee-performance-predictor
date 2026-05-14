# 🚀 Employee Performance Predictor using Data Analytics

## 📌 Project Overview
Employee Performance Predictor is a Machine Learning project developed to analyze and predict employee performance using HR-related data such as age, experience, salary, department, training hours, and previous ratings.

This project simulates a real-world HR analytics system where companies can identify high-performing employees, improve workforce productivity, and support data-driven HR decisions.

---

# 🎯 Problem Statement
Organizations often struggle to evaluate employee performance effectively using traditional methods.

This project helps solve that problem by:
- Predicting employee performance using Machine Learning
- Identifying high and low performers
- Supporting HR decision-making
- Improving employee development strategies

---

# 💡 Business Use Cases
✔ Employee Performance Analysis  
✔ HR Decision Support  
✔ Training & Development Planning  
✔ Promotion Strategy  
✔ Workforce Productivity Analysis  

---

# 🧠 Machine Learning Workflow

```text
Employee Data
      ↓
Data Cleaning
      ↓
Exploratory Data Analysis (EDA)
      ↓
Feature Engineering
      ↓
Model Training
      ↓
Prediction
      ↓
HR Insights

🛠 Tech Stack
Programming Language
Python
Libraries Used
Pandas
NumPy
Matplotlib
Seaborn
Scikit-learn
Streamlit


📂 Project Structure

Employee-Performance-Predictor/
│
├── data/
│   └── employee_data.csv
│
├── src/
│   ├── create_dataset.py
│   ├── analysis.py
│   ├── main.py
│   ├── predict.py
│   └── app.py
│
├── images/
│   ├── performance_distribution.png
│   ├── salary_vs_performance.png
│   ├── experience_vs_performance.png
│   ├── correlation_matrix.png
│   └── confusion_matrix.png
│
├── README.md
├── requirements.txt


📊 Dataset Features

Feature	Description
Age	Employee age
Experience	Years of experience
Salary	Employee salary
Department	HR / IT / Sales / Finance
Training_Hours	Training completed
Previous_Rating	Past performance rating
Performance	Target variable

🔍 Exploratory Data Analysis (EDA)

Performed:

Employee performance distribution analysis
Salary vs performance analysis
Experience vs performance analysis
Correlation heatmap

Generated Visualizations:

Performance Distribution Chart
Salary Boxplot
Experience Boxplot
Correlation Matrix


🤖 Machine Learning Model

Model Used
Random Forest Classifier
Why Random Forest?
Handles non-linear relationships
High accuracy
Robust against overfitting
Industry-relevant algorithm


📈 Model Evaluation

Evaluation Metrics:

Accuracy Score
Classification Report
Confusion Matrix

Approximate Accuracy:
85%+

💻 Streamlit Web Application

A Streamlit web app was developed for real-time employee performance prediction.

Features:

✔ User Input Form
✔ Real-time Prediction
✔ Simple Interactive UI


▶️ How to Run the Project

1️⃣ Clone Repository
git clone <your_repository_link>

2️⃣ Create Virtual Environment
Windows
python -m venv venv
venv\Scripts\activate

Mac/Linux
python3 -m venv venv
source venv/bin/activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Generate Dataset
python src/create_dataset.py

5️⃣ Run EDA
python src/analysis.py

6️⃣ Train Model
python src/main.py

7️⃣ Run Prediction System
python src/predict.py

8️⃣ Launch Streamlit App
streamlit run src/app.py

📸 Project Outputs
Generated Outputs

✔ Dataset CSV
✔ EDA Graphs
✔ Confusion Matrix
✔ Prediction Results
✔ Streamlit Web App

🧪 Virtual Simulation

This project uses synthetic employee data to simulate a real HR analytics environment.

The AI model predicts whether an employee is:

High Performer
Medium Performer
Low Performer

based on multiple employee attributes.


🚀 Future Improvements

Real HR Dataset Integration
Deep Learning Models
Employee Attrition Prediction
Advanced Dashboard
Cloud Deployment
Real-time HR Analytics System
