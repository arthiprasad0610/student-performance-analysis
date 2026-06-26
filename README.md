# Student Performance Analysis Dashboard

A comprehensive data analytics and engineering project for processing, analyzing, and visualizing student academic performance, attendance records, and departmental trends. This project features a complete Python analytics pipeline that cleans raw student data, engineers educational features, performs exploratory data analysis (EDA), and generates 15 high-quality visualization assets ready for reporting and integration with BI dashboards.

---

## 🎯 Project Overview

This project simulates a complete data analytics lifecycle:
1. **Data Cleaning & Standardization**: Ingests raw messy data, handles missing values, cleans column headers, removes duplicates, and clips out-of-range values.
2. **Feature Engineering**: Generates educational metrics including component percentages, grading distributions, performance categorizations, overall rank, and department-wise rankings.
3. **Exploratory Data Analysis (EDA)**: Programmatically extracts high-level insights (e.g., pass/fail rates, top scorers, department-level comparisons, and correlation analysis).
4. **Data Visualization**: Automatically exports graphical charts (distributions, heatmaps, boxplots, trends) to serve as reports or visual assets.
5. **Interactive Dashboard Source**: Outputs clean structured CSV format optimized for instant import into Power BI.

---

## 🚀 Key Insights Extracted

Based on our pipeline execution on the student dataset:
* **Academic Highlights**: The average class percentage is **49.57%**, with **Kavya Iyer** (CSE) being the top performer with **58.97%** total marks.
* **Pass Rate**: The pipeline uses a pass threshold of **40%**, showing a pass rate of **92.0%** (46 students pass, 4 fail).
* **Department Performance**: 
  * **Best Performing**: **CSE** (Average: 54.1%, Pass Rate: 100%)
  * **Needs Improvement**: **MECH** (Average: 41.67%, Pass Rate: 50%)
* **Attendance Impact**: There is an extremely strong positive correlation of **0.99** between student attendance and overall performance percentage, highlighting attendance as the single strongest predictor of academic success.

---

## 📁 Project Structure

```text
student-performance-dashboard/
├── data/
│   └── students_raw.csv          # Raw student CSV dataset
├── src/
│   ├── data_cleaning.py          # Standardizes, validates, and cleans raw CSV
│   ├── feature_engineering.py    # Calculates marks, grades, ranks, and categories
│   ├── exploratory_analysis.py   # Runs overview stats, department comparisons & correlation
│   └── visualizations.py         # Generates 15 charts (scatter plots, boxplots, heatmap, etc.)
├── output/
│   ├── students_cleaned.csv      # Cleaned and enriched dataset ready for BI tools
│   └── visualizations/           # Generated charts and dashboards
├── main.py                       # Main execution script running the complete pipeline
├── requirements.txt              # Project dependencies list
└── README.md                     # Documentation
```

---

## ⚙️ Educational Configuration & Grading System

### 1. Maximum Marks Configuration
* **Internal Marks**: Max 50
* **External Marks**: Max 100
* **Assignment Marks**: Max 20
* **Lab Marks**: Max 25
* **Total Max Marks**: 195

### 2. Grading Scale
* **A+**: Percentage $\ge$ 90%
* **A**: 80% $\le$ Percentage $<$ 90%
* **B**: 70% $\le$ Percentage $<$ 80%
* **C**: 60% $\le$ Percentage $<$ 70%
* **D**: 50% $\le$ Percentage $<$ 60%
* **F**: Percentage $<$ 50% (Fail threshold is set to 40% in result calculation, but standard passing grade D starts at 50%)

### 3. Attendance & Performance Categorization
* **Attendance Categories**:
  * **Excellent**: $\ge$ 90%
  * **Good**: 75% to 89%
  * **Average**: 60% to 74%
  * **Poor**: $<$ 60%
* **Performance Categories**:
  * **Excellent**: $\ge$ 85%
  * **Good**: 70% to 84%
  * **Average**: 55% to 69%
  * **Poor**: $<$ 55%

---

## 🛠️ Technologies Used

* **Python 3.9+** (Core programming language)
* **Pandas** (Data cleaning, manipulation, and feature engineering)
* **NumPy** (Numerical and array operations)
* **Matplotlib & Seaborn** (Data visualization & statistical plots)
* **Power BI** (Target BI dashboard tool for interactive visual analysis)

---

## 🏁 Setup & How to Run

### 1. Prerequisites
Ensure you have Python 3.9 or higher installed on your local environment.

### 2. Installation
Initialize a virtual environment, activate it, and install dependencies:

```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment (Windows Command Prompt)
.venv\Scripts\activate.bat

# Activate virtual environment (Windows PowerShell)
.\.venv\Scripts\Activate.ps1

# Install requirements
pip install -r requirements.txt
```

### 3. Run the Analytics Pipeline
Execute the full pipeline from the project root:

```bash
python main.py
```
This automatically runs all cleaning, engineering, analysis, and plotting phases, creating the files inside the `output/` directory.

### 4. Running Standalone Modules
Each script in the `src/` directory is equipped with a standalone testing block that dynamically locates paths and runs isolated test verification:
```bash
# Run cleaning module test
python src/data_cleaning.py

# Run feature engineering test
python src/feature_engineering.py

# Run exploratory analysis test
python src/exploratory_analysis.py

# Run visualizations generator test
python src/visualizations.py
```

---

## 📊 Visualizations Generated

The visualization suite exports 15 png charts to `output/visualizations/`:
* `01_department_performance.png`: Horizontal bar showing average scores per department.
* `02_students_per_department.png`: Distribution of students across departments.
* `03_gender_distribution.png`: Male/Female ratio.
* `04_grade_distribution.png`: Percentage breakdown of student letter grades.
* `05_pass_fail_distribution.png`: Quick representation of pass rates.
* `06_percentage_histogram.png`: Score distributions with mean/median lines.
* `07_attendance_vs_percentage.png`: Correlation scatter plot with trend line.
* `08_semester_performance.png`: Semester-by-semester score trends.
* `09_department_boxplot.png`: Marks variance within each department.
* `10_top_students.png`: Top 10 scorers highlighting name and department.
* `11_correlation_heatmap.png`: Matrix showing relationships between attendance, marks, and percentage.
* `12_performance_categories.png` / `13_attendance_categories.png`: Categorization distributions.
* `14_marks_components.png`: Average marks contribution per component (lab, assignment, internal, external) by department.
* `15_dashboard_summary.png`: An all-in-one reporting grid combining KPIs, trend charts, and distribution pies.

---

## 📈 Power BI Integration

To construct an interactive dashboard using the processed data:
1. Open **Power BI Desktop**.
2. Select **Get Data** ➔ **Text/CSV**.
3. Select the file: `output/students_cleaned.csv`.
4. Click **Load**.
5. Map fields to interactive visual charts, using `student_id` for relationships and `percentage`/`attendance` as numeric indicators.