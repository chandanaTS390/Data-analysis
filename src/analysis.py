import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the dataset
df = pd.read_csv('data/employee_salaries.csv')

# 2. Sort employees by salary (descending) and calculate department averages
top_earners = df.sort_values(by='Salary', ascending=False)
dept_avg = df.groupby('Department')['Salary'].mean().sort_values(ascending=False)

print("Top 5 Highest Paid Employees:")
print(top_earners[['Name', 'Department', 'Role', 'Salary']].head())

# 3. Chart 1: Average Salary by Department
plt.figure(figsize=(8, 5))
dept_avg.plot(kind='bar', color='#2b5c8f')
plt.title('Average Salary by Department (INR)')
plt.xlabel('Department')
plt.ylabel('Average Salary')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('Images/avg_salary_by_dept.png')
plt.close()

# 4. Chart 2: Experience vs. Salary
plt.figure(figsize=(8, 5))
plt.scatter(df['ExperienceYears'], df['Salary'], color='#d95f02', s=80)
plt.title('Experience (Years) vs. Annual Salary')
plt.xlabel('Years of Experience')
plt.ylabel('Annual Salary (INR)')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('Images/experience_vs_salary.png')
plt.close()

# 5. Chart 3: Average Salary by Location (NEW!)
loc_avg = df.groupby('Location')['Salary'].mean().sort_values(ascending=False)
plt.figure(figsize=(8, 5))
loc_avg.plot(kind='bar', color='#1b9e77')
plt.title('Average Salary by Office Location (INR)')
plt.xlabel('City')
plt.ylabel('Average Salary')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('Images/avg_salary_by_location.png')
plt.close()

print("\nAll 3 charts successfully saved to the images/ folder!")

