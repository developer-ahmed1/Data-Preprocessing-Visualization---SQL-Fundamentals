# Task 05: Data Preprocessing, Visualization & SQL Fundamentals

An end-to-end data science pipeline written in Python that implements data cleaning, feature engineering, statistical data visualization, SQL relational database operations, and automated Microsoft Word report generation.

This project was developed for **Task 05 of the PKCERT AI & Software Development Internship**.

## Features

- **Data Preprocessing (Part A)**:
  - Artificially injects and programmatically drops duplicate records.
  - Imputes missing values: median imputation for `Age` (robust to outliers), mode imputation for `Embarked`, and placeholder categorization for `Cabin`.
  - Mitigates outliers in numerical columns using the Interquartile Range (IQR) method and caps values at the boundaries.
- **Data Visualization (Part B)**:
  - Generates 5 high-quality charts using Matplotlib and Seaborn, saved as PNG images:
    - Histogram showing the distribution of passenger ages.
    - Boxplot highlighting the fare distribution across different passenger classes.
    - Correlation heatmap of numeric variables.
    - Bar chart representing survival rates by passenger class.
    - Scatter plot mapping passenger age vs. capped fare colored by survival status.
- **Feature Engineering (Part C)**:
  - Identifies and encodes nominal categorical columns (`Sex`, `Embarked`) using One-Hot Encoding.
  - Normalizes and standardizes numeric columns (`Age`, `Fare`) utilizing Z-score scaling.
- **SQL & Python Integration (Part D)**:
  - Creates a relational database (`titanic.db`) using Python's SQLite module.
  - Splits the data into two normalized relational tables (`passengers` and `tickets`) linked by a foreign key.
  - Executes SQL queries utilizing `SELECT`, `WHERE`, `GROUP BY`, and `INNER JOIN` statements and prints results.
- **Programmatic Report Generation**:
  - Automatically compiles a technical report (`Task_05_Report.docx`) with corporate styling, embedded charts, styled SQL query tables, and placeholders for terminal logs.

---

## Workspace Structure

```text
├── plots/                         # Directory containing visualization images
│   ├── age_vs_fare_scatter.png
│   ├── boxplot_fare.png
│   ├── correlation_heatmap.png
│   ├── histogram_age.png
│   └── survival_rate_by_class.png
├── titanic_raw.csv                # Raw dataset downloaded from source
├── titanic_cleaned.csv            # Cleaned CSV data
├── titanic_features.csv           # Feature-engineered CSV data
├── titanic.db                     # Relational SQLite database
├── Task_05_Report.docx            # Polished Word report
├── data_pipeline.py               # Main Python execution script
└── README.md                      # Project documentation
```

---

## Getting Started

### Prerequisites
Make sure Python 3.x is installed on your system. Install the required libraries:

```bash
pip install pandas seaborn matplotlib scikit-learn python-docx
```

### Running the Pipeline
Execute the main script to run the entire pipeline, run SQL queries, and generate the report:

```bash
python data_pipeline.py
```

Upon successful execution, you will see a detailed text printout in your terminal showing the data cleaning status, scaling verification, and the output of SQL queries. The new `.csv` files, SQLite database file, `plots/` folder, and `Task_05_Report.docx` report file will be created in the current directory.
