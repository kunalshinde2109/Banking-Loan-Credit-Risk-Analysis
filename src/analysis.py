
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "processed" / "Loan_default_cleaned.csv"
REPORT_DIR = BASE_DIR / "reports"

# Load cleaned data
df = pd.read_csv(DATA_FILE)

# Overall summary
overall_summary = pd.DataFrame({
    "Metric": [
        "Total Applications",
        "Total Defaults",
        "Default Rate (%)",
        "Average Income",
        "Average Loan Amount",
        "Average Credit Score",
        "Average Interest Rate"
    ],
    "Value": [
        len(df),
        int(df["Default"].sum()),
        round(df["Default"].mean() * 100, 2),
        round(df["Income"].mean(), 2),
        round(df["LoanAmount"].mean(), 2),
        round(df["CreditScore"].mean(), 2),
        round(df["InterestRate"].mean(), 2)
    ]
})

overall_summary.to_csv(REPORT_DIR / "overall_analysis.csv", index=False)

# Loan purpose analysis
purpose_analysis = df.groupby("LoanPurpose")["Default"].agg(
    Applicants="count",
    Default_Rate="mean"
).sort_values("Default_Rate", ascending=False)

purpose_analysis["Default_Rate"] = (
    purpose_analysis["Default_Rate"] * 100
).round(2)

purpose_analysis.to_csv(REPORT_DIR / "loan_purpose_analysis.csv")

# Employment analysis
employment_analysis = df.groupby("EmploymentType")["Default"].agg(
    Applicants="count",
    Default_Rate="mean"
).sort_values("Default_Rate", ascending=False)

employment_analysis["Default_Rate"] = (
    employment_analysis["Default_Rate"] * 100
).round(2)

employment_analysis.to_csv(REPORT_DIR / "employment_analysis.csv")

# Default vs non-default analysis
financial_analysis = df.groupby("Default")[
    ["Income", "LoanAmount", "CreditScore", "InterestRate", "DTIRatio"]
].mean().round(2)

financial_analysis.to_csv(REPORT_DIR / "financial_analysis.csv")

print("Analysis completed successfully!")
print("\nOverall Summary:")
print(overall_summary)

print("\nLoan Purpose Analysis:")
print(purpose_analysis)

print("\nEmployment Analysis:")
print(employment_analysis)

print("\nFinancial Analysis:")
print(financial_analysis)
