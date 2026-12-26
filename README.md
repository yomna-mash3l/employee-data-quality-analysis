# Employee Dataset — Data Investigation, Cleaning & Exploratory Data Analysis

## 📌 Project Overview

This project focuses on investigating, cleaning, assessing, and exploring an employee dataset using Python.

The main goal is to identify data quality issues, apply appropriate cleaning techniques, preserve data integrity, and perform exploratory data analysis to uncover patterns and insights within the dataset.

Rather than automatically modifying every suspicious value, the project uses validation rules and quality-status indicators to distinguish valid data from missing, invalid, or questionable records.

The project is organized into two main phases:

- **Phase 1:** Data Investigation, Cleaning & Quality Assessment.
- **Phase 2:** Exploratory Data Analysis (EDA).

## 🎯 Project Objectives

- Investigate the dataset structure and understand its characteristics.
- Identify missing values, duplicated records, and inconsistent data.
- Detect invalid values and potential outliers.
- Apply appropriate data cleaning and standardization techniques.
- Build a reusable data wrangling function.
- Assess the quality of the cleaned dataset.
- Explore numerical and categorical variables.
- Analyze relationships between employee attributes.
- Extract meaningful findings and insights through data visualization.

## 📂 Dataset Description

The dataset contains employee-related information, including:

| Column | Description |
|---|---|
| emp_id | Employee identifier |
| full_name | Employee full name |
| age | Employee age |
| salary_usd | Employee salary value |
| city | Employee city |
| department | Employee department |
| join_date | Employee joining date |
| performance_score | Employee performance score |
| is_active | Employee active status |

## 🛠️ Tools & Technologies

- **Python**
- **Pandas** — Data manipulation and cleaning
- **NumPy** — Numerical operations
- **Matplotlib** — Data visualization
- **Seaborn** — Statistical visualization
- **Jupyter Notebook** — Data investigation and analysis
- **Git & GitHub** — Version control

---

# 🔍 Phase 1: Data Investigation & Cleaning

## 1. Data Investigation

- Dataset structure and dimensions
- Data types inspection
- Missing values analysis
- Duplicate records detection
- Categorical values inspection
- Numerical values validation

## 2. Data Cleaning

The cleaning process included:

- Removing fully duplicated records.
- Handling missing and invalid age values.
- Standardizing categorical values.
- Cleaning and converting salary values to numeric format.
- Parsing dates with different formats.
- Validating performance scores.
- Standardizing employee active-status values.
- Preserving original values where needed for traceability.

## 3. Data Quality Assessment

Quality-status columns were created to identify records that are valid or require further investigation.

Examples include:

- `age_status`
- `salary_status`
- `performance_status`
- `join_date_status`

This approach helps prevent questionable values from being silently treated as valid observations.

## 📊 Phase 1: Data Quality Findings

The original dataset contained **525 records and 9 columns**.

After removing 25 fully duplicated records, the cleaned dataset contains **500 records**.

### Salary Quality

| Status | Records | Percentage |
|---|---:|---:|
| Valid | 429 | 85.8% |
| Missing or Invalid Format | 42 | 8.4% |
| Invalid Non-positive Value | 17 | 3.4% |
| Needs Investigation | 12 | 2.4% |

### Performance Score Quality

| Status | Records | Percentage |
|---|---:|---:|
| Valid | 437 | 87.4% |
| Missing or Invalid Format | 44 | 8.8% |
| Statistical Outlier - Needs Review | 14 | 2.8% |
| Needs Investigation - Negative Value | 5 | 1.0% |

### Join Date Quality

| Status | Records | Percentage |
|---|---:|---:|
| Available | 467 | 93.4% |
| Unknown | 33 | 6.6% |

### Additional Findings

- 8 records have an age of 12 and require further investigation.
- 141 records (28.2%) have an unknown city.
- 128 records (25.6%) have an unknown department.
- The active-status field contains 196 Yes, 200 No, 28 Maybe, and 76 Unknown records.

---

# 📊 Phase 2: Exploratory Data Analysis (EDA)

The second phase focuses on exploring the cleaned dataset, understanding variable distributions, comparing employee groups, and identifying descriptive patterns.

## 1. Numerical Analysis

The analysis covered:

- Age distribution.
- Salary distribution.
- Performance score distribution.
- Histograms and boxplots to understand data spread and identify unusual observations.

### Key Findings

- The valid salary subset contains 429 records, with a mean of approximately **2,497.40 USD** and a median of **2,491.87 USD**.
- The valid performance subset contains 437 records, with a mean score of approximately **2.98** and a median of **3.00**.
- Eight age records were identified with a value of 12 and flagged for investigation.

## 2. Categorical Analysis

The following categorical variables were explored:

- Department
- City
- Active Status

### Key Findings

- IT is the largest named department, representing 18.8% of the dataset.
- Cairo is the most represented known city, accounting for 23.2% of records.
- Cairo and Alexandria together represent 44.8% of all employee records.
- Unknown and Maybe active-status values together account for 20.8% of records.

## 3. Bivariate Analysis

Relationships between numerical and categorical variables were explored through grouped comparisons.

The analysis included:

- Median Salary by Department.
- Median Salary by City.
- Mean Performance Score by Department.
- Mean Performance Score by City.

### Key Findings

- IT has the highest mean salary among departments, approximately 2,723.21 USD.
- HR has the highest median salary among departments, approximately 2,872.00 USD.
- Mansoura has the highest observed mean salary among cities, approximately 2,722.59 USD.
- Finance has the highest mean performance score among named departments, approximately 3.14.
- Giza and Cairo have the highest mean performance score by city, approximately 3.05.
- Tanta has the lowest mean performance score, approximately 2.59.

These comparisons are descriptive and do not establish causal relationships.

## 4. Data Visualization

The EDA notebook includes visualizations such as:

- Histograms and boxplots for numerical variables.
- Bar charts for categorical distributions.
- Salary comparisons across departments and cities.
- Performance score comparisons across departments and cities.
- Data quality status visualizations.

## ⚠️ Data Quality Considerations & Limitations

- Salary values marked as requiring investigation are not automatically considered errors.
- The salary currency context and reporting period have not been documented.
- The official performance-score scale is unknown.
- Potential outliers are flagged for review rather than automatically removed.
- The Maybe active-status category is retained rather than treated as missing.
- Missing city and department values are represented as Unknown, not inferred or fabricated.
- Group comparisons are descriptive and may involve different sample sizes.

## 📁 Project Structure

```text
Employee-Dataset-Analysis/
│
├── Data Investigation.ipynb
├── EDA.ipynb
├── wrangle_function.py
├── cleaned_employees.csv
│
├── Employee_Data_Quality_Report.pdf
├── Employee_EDA_Phase_2_Report.pdf
│
├── requirements.txt
└── README.md
```

## ⚙️ How to Run the Project

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project directory:

```bash
cd Employee-Dataset-Analysis
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Open Jupyter Notebook:

```bash
jupyter notebook
```

Run the notebooks to explore the investigation, cleaning, and EDA workflows.

## 📄 Documentation

The project includes two separate reports:

- **Employee_Data_Quality_Report.pdf:** Documents Phase 1, including data investigation, cleaning decisions, data quality results, and recommendations.
- **Employee_EDA_Phase_2_Report.pdf:** Documents Phase 2, including exploratory analysis, visualizations, findings, and limitations.

## 🚀 Project Status

**Completed — Phase 1: Data Investigation & Cleaning**

**Completed — Phase 2: Exploratory Data Analysis**

Both phases are documented in separate reports and Jupyter notebooks.

## 👩‍💻 Author

**Yomna**

Computer Science Graduate | Data Science & Analytics