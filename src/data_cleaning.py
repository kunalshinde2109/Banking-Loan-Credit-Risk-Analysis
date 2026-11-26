
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

RAW_FILE = BASE_DIR / "data" / "raw" / "Loan_default.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "Loan_default_cleaned.csv"

# Load dataset
df = pd.read_csv(RAW_FILE)

# Remove unnecessary blank columns
df.columns = df.columns.str.strip()
df = df.loc[:, df.columns != ""]

# Remove duplicate rows
df = df.drop_duplicates()

# Handle missing values
for col in df.columns:
    if df[col].isnull().any():
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].median())
        else:
            mode_value = df[col].mode()
            if not mode_value.empty:
                df[col] = df[col].fillna(mode_value[0])

# Save cleaned dataset
df.to_csv(OUTPUT_FILE, index=False)

print("Data cleaning completed!")
print("Cleaned dataset saved:", OUTPUT_FILE)
print("Dataset shape:", df.shape)
print("Missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())
