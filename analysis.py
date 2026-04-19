import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create images folder if not exists
os.makedirs("images", exist_ok=True)

# Load dataset
df = pd.read_csv("data/employee_data.csv")

print("First 5 rows:\n", df.head())

# -------------------------------
# 1. Performance Count
# -------------------------------
plt.figure()
sns.countplot(x='Performance', data=df)
plt.title("Employee Performance Distribution")
plt.savefig("images/performance_distribution.png")
plt.close()

# -------------------------------
# 2. Salary vs Performance
# -------------------------------
plt.figure()
sns.boxplot(x='Performance', y='Salary', data=df)
plt.title("Salary vs Performance")
plt.savefig("images/salary_vs_performance.png")
plt.close()

# -------------------------------
# 3. Experience vs Performance
# -------------------------------
plt.figure()
sns.boxplot(x='Performance', y='Experience', data=df)
plt.title("Experience vs Performance")
plt.savefig("images/experience_vs_performance.png")
plt.close()

# -------------------------------
# 4. Correlation Heatmap
# -------------------------------
plt.figure()
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.title("Correlation Matrix")
plt.savefig("images/correlation_matrix.png")
plt.close()

print("All graphs saved in images folder!")