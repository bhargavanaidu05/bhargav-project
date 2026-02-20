import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("E:\collegeperformance.csv")

# Bar plot - Department-wise average marks
dept_avg = df.groupby('Department')['Marks (%)'].mean()
dept_avg.plot(kind='bar', color='skyblue')
plt.title('Average Marks by Department')
plt.xlabel('Department')
plt.ylabel('Average Marks (%)')
plt.show()

# Pie chart - Gender distribution
df['Gender'].value_counts().plot(kind='pie', autopct='%1.1f%%', startangle=90)
plt.title('Gender Distribution')
plt.ylabel('')
plt.show()

# Scatter plot - Attendance vs Marks
sns.scatterplot(x='Attendance (%)', y='Marks (%)', hue='Department', data=df)
plt.title('Attendance vs Marks')
plt.show()

# Box plot - Marks by Department
sns.boxplot(x='Department', y='Marks (%)', data=df)
plt.title('Marks Distribution by Department')
plt.show()
