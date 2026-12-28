# Sales-Data-Analysis-Project
A Python-based Sales Data Analysis project focused on data cleaning, validation, and Exploratory Data Analysis (EDA). Using Pandas, NumPy, Matplotlib, and Seaborn, it transforms raw sales data into analysis-ready datasets and explores sales performance across products, categories, cities, and months through visualizations.

# Project Objectives

-> Understand and explore the raw sales dataset.
-> Handle missing values and duplicate records.
-> Standardize inconsistent text values.
-> Identify invalid dates and numerical values.
-> Perform sales validation by comparing actual and calculated sales.
-> Prepare separate datasets for further analysis.
-> Analyze sales performance across products, categories, cities, and months.
-> Visualize sales trends using graphs.

# Project Workflow

1. Data Understanding
2. Data Cleaning
3. Data Validation
4. Dataset Preparation
   Created three separate datasets:
  a. cleaned_sales_data.csv -> Contains the cleaned master dataset after duplicate removal, standardization, and validation. Problematic records are retained and     flagged.
  b. analysis_ready_sales_data.csv -> Contains records with valid dates, positive quantities, and positive unit prices.
  c. completed_sales_data.csv -> Contains completed orders selected from the analysis-ready dataset. This dataset is used for EDA.
5. Exploratory Data Analysis (EDA)
  a. Overall Sales Analysis
  b. Product-wise Sales Analysis
  c. Category-wise Sales Analysis
  d. City-wise Sales Analysis
  e. Monthly Sales Analysis
6. Data Visualization

# What I Learned

Through this project, I learned:
-> How to work with CSV datasets using Pandas.
-> How to handle missing values and duplicate records.
-> How to standardize inconsistent data.
-> How to identify invalid values and perform data validation.
-> How to create analysis-ready datasets.
-> How to perform Exploratory Data Analysis.
-> How to group and aggregate data using Pandas.
-> How to create meaningful visualizations using Matplotlib and Seaborn.
-> How to organize a data analysis project into separate Python files.

# Conclusion
This project provided practical experience in the data analysis process, starting from raw data exploration and cleaning to validation, dataset preparation, and exploratory data analysis. It helped me understand how data quality affects analysis and how Python libraries can be used to transform raw data into meaningful information.
