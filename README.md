Employee Dataset — Data Investigation, Cleaning & Quality Assessment

📌 Project Overview

This project focuses on investigating, cleaning, and assessing the quality of an employee dataset using Python.

The main goal is to identify data quality issues, apply appropriate cleaning techniques, preserve data integrity, and prepare a reliable dataset for further exploratory data analysis (EDA).

Rather than automatically modifying every suspicious value, the project uses validation rules and quality-status indicators to distinguish valid data from missing, invalid, or questionable records.

🎯 Project Objectives

Investigate the dataset structure and understand its characteristics.

Identify missing values, duplicated records, and inconsistent data.

Detect invalid values and potential outliers.

Apply appropriate data cleaning and standardization techniques.

Build a reusable data wrangling function.

Assess the quality of the cleaned dataset.

Prepare the dataset for exploratory data analysis and insight generation.

📂 Dataset Description

The dataset contains employee-related information, including:

Column

Description

emp_id

Employee identifier

full_name

Employee full name

age

Employee age

salary_usd

Employee salary value

city

Employee city

department

Employee department

join_date

Employee joining date

performance_score

Employee performance score

is_active

Employee active status

🛠️ Tools & Technologies

Python

Pandas — Data manipulation and cleaning

NumPy — Numerical operations

Matplotlib — Data visualization

Seaborn — Statistical visualization

Jupyter Notebook — Data investigation and analysis

Git & GitHub — Version control

🔍 Project Workflow

1. Data Investigation

Dataset structure and dimensions

Data types inspection

Missing values analysis

Duplicate records detection

Categorical values inspection

Numerical values validation

2. Data Cleaning

The cleaning process included:

Removing fully duplicated records.

Handling missing and invalid age values.

Standardizing categorical values.

Cleaning and converting salary values to numeric format.

Parsing dates with different formats.

Validating performance scores.

Standardizing employee active-status values.

Preserving original values where needed for traceability.

3. Data Quality Assessment

Quality-status columns were created to identify records that are valid or require further investigation.

Examples include:

salary_status

performance_status

join_date_status

This approach helps prevent questionable values from being silently treated as valid observations.

📊 Initial Data Quality Findings

The original dataset contained 525 records and 9 columns.

After removing 25 fully duplicated records, the cleaned dataset contains 500 records.

Salary Quality

Status

Records

Percentage

Valid

429

85.8%

Missing or Invalid Format

42

8.4%

Invalid Non-positive Value

17

3.4%

Needs Investigation

12

2.4%

Performance Score Quality

Status

Records

Percentage

Valid

437

87.4%

Missing or Invalid Format

44

8.8%

Statistical Outlier - Needs Review

14

2.8%

Needs Investigation - Negative Value

5

1.0%

Join Date Quality

Status

Records

Percentage

Available

467

93.4%

Unknown

33

6.6%

Additional Findings

141 records (28.2%) have an unknown city.

128 records (25.6%) have an unknown department.

The active-status field contains 196 Yes, 200 No, 28 Maybe, and 76 Unknown records.

⚠️ Data Quality Considerations

Salary values marked as requiring investigation are not automatically considered errors.

The salary currency context and reporting period have not been documented.

Performance-score outliers and negative values are flagged for review because the valid scoring scale is unknown.

The Maybe active-status category is retained rather than treated as missing.

Missing city and department values are represented as Unknown, not inferred or fabricated.

📁 Project Structure

Employee-Dataset-Analysis/
│
├── Data Investigation.ipynb
├── wrangle_function.py
├── cleaned_employees.csv
├── Employee_Data_Quality_Report.pdf
├── requirements.txt
└── README.md

⚙️ How to Run the Project

Clone the repository:

git clone <repository-url>

Navigate to the project directory:

cd Employee-Dataset-Analysis

Create and activate a virtual environment:

python -m venv .venv

Windows:

.venv\Scripts\activate

Install the required libraries:

pip install -r requirements.txt

Open the notebook:

jupyter notebook

Run the notebook cells to explore the investigation and cleaning process.

🚧 Project Status

Current Stage: Data Investigation & Cleaning Completed — EDA In Progress

Upcoming work:

Numerical and categorical exploratory analysis.

Data distribution analysis and visualizations.

Relationships between employee attributes.

Analytical findings and insights.

Final EDA documentation.

📄 Documentation

The Employee_Data_Quality_Report.pdf file provides a detailed summary of the investigation, cleaning decisions, data quality results, limitations, and recommendations.

👩‍💻 Author

Yomna

Computer Science Graduate | Data Science & Analytics