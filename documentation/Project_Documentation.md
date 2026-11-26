# Banking Loan & Credit Risk Analysis — Project Documentation

## 1. Project Overview
Banking Loan & Credit Risk Analysis is a data analysis project focused on exploring loan application data and identifying patterns associated with loan defaults.

The project uses Python-based Exploratory Data Analysis (EDA) to examine borrower financial characteristics, loan attributes, and loan repayment outcomes.

## 2. Project Objectives
- Analyze loan default distribution.
- Explore applicant financial characteristics.
- Analyze loan amount, interest rate, and credit score.
- Compare default rates across loan purposes and employment types.
- Explore borrower profile characteristics.
- Identify potential patterns associated with loan defaults.
- Develop business-oriented recommendations.

## 3. Dataset
The dataset contains applicant information, loan details, financial attributes, and a loan default indicator.

### Dataset Columns
- Age
- Income
- LoanAmount
- CreditScore
- MonthsEmployed
- NumCreditLines
- InterestRate
- LoanTerm
- DTIRatio
- Education
- EmploymentType
- MaritalStatus
- HasMortgage
- HasDependents
- LoanPurpose
- HasCoSigner
- Default

## 4. Tools and Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- Excel

## 5. Analysis Process
### Data Inspection
Examined dataset structure, column types, missing values, duplicates, and statistical summaries.

### Data Cleaning
Reviewed the dataset structure and removed the unnecessary blank column from the dataset.

### Exploratory Data Analysis
Analyzed numerical and categorical variables using descriptive statistics and visualizations.

### Comparative Analysis
Compared financial and borrower characteristics between default and non-default groups.

### Risk Factor Analysis
Examined default rates across loan purpose, employment type, mortgage status, dependents, co-signer status, and financial characteristics.

### Correlation Analysis
Used a correlation heatmap to explore relationships between numerical variables.

## 6. Business Questions
- What is the overall loan default rate?
- How do income and loan amount differ between default and non-default applicants?
- How do credit scores relate to loan default?
- Which loan purposes have relatively higher default rates?
- How do employment types compare in default rates?
- How are interest rates and DTI ratios related to loan outcomes?
- What borrower characteristics can be explored for risk assessment?

## 7. Project Structure
- data/raw — Original dataset
- data/processed — Processed dataset
- documentation — Project documentation and data dictionary
- notebooks — EDA notebook
- outputs/screenshots — Analysis screenshots
- reports — Findings, recommendations, and executive summary
- sql — SQL analysis queries
- src — Python source files
- dashboard — Reserved for future dashboard work

## 8. Business Recommendations
The analysis can support further investigation of borrower repayment capacity, financial risk indicators, loan purpose, employment characteristics, and loan portfolio performance.

## 9. Conclusion
This project demonstrates an exploratory data analysis workflow using Python to examine banking loan data, explore credit risk patterns, and develop business-oriented recommendations.

## 10. Disclaimer
This project is an exploratory analysis of a dataset and does not represent an actual bank's lending policy or a production credit scoring model.
