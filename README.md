# Employee Salary Data Analysis

## Project Objective
This project analyzes employee compensation across different departments, experience levels, and office locations. The goal is to identify top-paying departments, understand how years of experience impact salary growth, and highlight top earners in the organization.

## Project Structure
```text
Data-analysis/
├── data/
│   └── employee_salaries.csv       # Raw employee compensation dataset
├── notebooks/
│   └── .gitkeep                    # Placeholder for exploratory notebooks
├── src/
│   └── analysis.py                 # Python script for data analysis & plotting
├── images/
│   ├── avg_salary_by_dept.png      # Bar chart of department average salaries
│   └── experience_vs_salary.png    # Scatter plot of experience vs. salary
└── README.md                       # Project documentation
```

## How to Run
1. Clone this repository to your local machine:
   ```bash
   git clone https://github.com
   cd Data-analysis
   ```
2. Install the required Python libraries:
   ```bash
   pip install pandas matplotlib
   ```
3. Run the analysis script to generate insights and charts:
   ```bash
   python src/analysis.py
   ```

## Key Visuals & Insights

### 1. Average Salary by Department
![Average Salary by Department](images/avg_salary_by_dept.png)
* **Insight:** Engineering leads all departments with the highest average compensation (~₹15.3L), followed closely by Data Science (~₹10.7L), reflecting a strong premium for technical and analytical roles.

### 2. Experience vs. Annual Salary
![Experience vs Salary](images/experience_vs_salary.png)
* **Insight:** There is a strong positive correlation between years of experience and annual salary. Employees with 6+ years of experience consistently earn above ₹13L, whereas entry-level roles (1–2 years) cluster between ₹6L and ₹7.5L.

### 3. Average Salary by Office Location
![Average Salary by Location](images/avg_salary_by_location.png)
* **Insight:** Bengaluru offers the highest average compensation (~₹14.3L) among all office locations, driven by the concentration of senior Engineering and Data Science roles in the city.


## Important Code Snippets
Sorting employee records by salary and computing department-level averages using `pandas`:

```python
# Sort employees by salary in descending order
top_earners = df.sort_values(by='Salary', ascending=False)

# Calculate mean salary per department
dept_avg = df.groupby('Department')['Salary'].mean().sort_values(ascending=False)
```

## Conclusion
Technical departments (Engineering and Data Science) command the highest average pay, and tenure is the strongest driver of salary progression across all roles. Standardized compensation bands can help maintain fairness as employees gain experience.

## Future Scope
* Expand the dataset to include performance ratings and annual bonuses.
* Build an interactive dashboard in Power BI to filter salaries by city and role.
* Train a linear regression model to predict expected salary based on experience and department.
