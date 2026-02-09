import pandas as pd
import numpy as np
from datetime import datetime

print("="*70)
print("WEEK 5 EDA - DATA QUALITY CHECKS")
print("="*70)
print(f"\nAnalysis started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

df = pd.read_csv('data/raw/Week-5-Student-Scores.csv')
print("✓ Dataset loaded successfully!\n")

print("-"*70)
print("INITIAL DATA DIAGNOSTICS")
print("-"*70)

rows, cols = df.shape
print(f"\n1. DATASET SHAPE:")
print(f"   Rows: {rows}")
print(f"   Columns: {cols}")

print(f"\n2. COLUMN INFORMATION:")
print(df.info())

print(f"\n3. MISSING VALUES PER COLUMN:")
missing_values = df.isnull().sum()
print(missing_values)
print(f"\n   Total missing values: {missing_values.sum()}")

duplicate_count = df.duplicated().sum()
print(f"\n4. DUPLICATE ROWS:")
print(f"   Number of duplicates: {duplicate_count}")

numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()

diagnostics_data = {
    'Metric': [
        'Total Rows (Original)',
        'Total Columns',
        'Duplicate Rows Found',
        'Total Missing Values'
    ],
    'Value': [
        rows,
        cols,
        duplicate_count,
        missing_values.sum()
    ]
}

for col in numeric_cols:
    diagnostics_data['Metric'].append(f'Missing - {col}')
    diagnostics_data['Value'].append(df[col].isnull().sum())

diagnostics_df = pd.DataFrame(diagnostics_data)

diagnostics_df.to_csv('outputs/diagnostics_table.csv', index=False)
print("\n✓ Diagnostics table saved to: outputs/diagnostics_table.csv")

print("\n" + "-"*70)
print("DATA CLEANING PROCESS")
print("-"*70)

df_cleaned = df.copy()

print("\n1. HANDLING MISSING VALUES:")
for col in numeric_cols:
    missing_count = df_cleaned[col].isnull().sum()
    if missing_count > 0:
        median_value = df_cleaned[col].median()
        df_cleaned[col].fillna(median_value, inplace=True)
        print(f"   ✓ {col}: {missing_count} missing values filled with median ({median_value:.2f})")
    else:
        print(f"   ✓ {col}: No missing values")

print("\n2. HANDLING DUPLICATES:")
rows_before = df_cleaned.shape[0]
df_cleaned = df_cleaned.drop_duplicates()
rows_after = df_cleaned.shape[0]
rows_removed = rows_before - rows_after
print(f"   ✓ Removed {rows_removed} duplicate rows")
print(f"   ✓ Dataset reduced from {rows_before} to {rows_after} rows")

print("\n" + "-"*70)
print("POST-CLEANING VERIFICATION")
print("-"*70)

print(f"\n✓ Missing values remaining: {df_cleaned.isnull().sum().sum()}")
print(f"✓ Duplicate rows remaining: {df_cleaned.duplicated().sum()}")
print(f"✓ Final dataset shape: {df_cleaned.shape}")

print("\n" + "-"*70)
print("SAVING CLEANED DATA")
print("-"*70)

df_cleaned.to_csv('data/processed/cleaned_student_scores.csv', index=False)
print("\n✓ Cleaned CSV saved to: data/processed/cleaned_student_scores.csv")

df_cleaned.to_excel('outputs/cleaned_student_scores.xlsx', index=False, sheet_name='Student_Data')
print("✓ Cleaned Excel file saved to: outputs/cleaned_student_scores.xlsx")

report = f"""
================================================================================
DATA QUALITY REPORT - WEEK 5 EDA PROJECT
================================================================================
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Analyst: Aobakwe

ORIGINAL DATA STATUS:
- Total Rows: {rows}
- Total Columns: {cols}
- Duplicate Rows: {duplicate_count}
- Total Missing Values: {missing_values.sum()}

CLEANING ACTIONS TAKEN:
- Missing values imputed using MEDIAN for numeric columns
- {rows_removed} duplicate rows removed

FINAL CLEANED DATA:
- Total Rows: {rows_after}
- Total Columns: {df_cleaned.shape[1]}
- Missing Values: {df_cleaned.isnull().sum().sum()}
- Duplicates: {df_cleaned.duplicated().sum()}

DATA QUALITY DECISIONS (for Excel Squad):

1. MISSING VALUE STRATEGY:
   • Used median imputation for numeric fields (Final_Score, Study_Hours_per_Week,
     Attendance_Rate) as median is more robust to outliers than mean and preserves
     the underlying distribution of the data.

2. DUPLICATE HANDLING:
   • Removed all duplicate rows ({rows_removed} total) to ensure each student record
     is unique and maintains data integrity for accurate statistical analysis.

3. DATA PRESERVATION RATIONALE:
   • Median imputation preserves sample size while minimizing bias from extreme values.
   • Complete removal of duplicates prevents double-counting in descriptive statistics
     and ensures valid conclusions.

4. QUALITY ASSURANCE:
   • Verified zero missing values and zero duplicates in final dataset.
   • Dataset reduced by {((rows_removed/rows)*100):.2f}% ensuring data reliability.

FILES DELIVERED TO TEAM:
✓ diagnostics_table.csv (for Khaya - Excel Squad)
✓ cleaned_student_scores.csv (for Celimpilo - Python Squad)
✓ cleaned_student_scores.xlsx (for Khaya & PowerBI)

================================================================================
"""

with open('outputs/data_quality_report.txt', 'w') as f:
    f.write(report)

print("✓ Data quality report saved to: outputs/data_quality_report.txt")

print("\n" + report)

print("="*70)
print("Q1 DATA QUALITY CHECKS COMPLETE!")
print("="*70)
print("\nNext steps:")
print("1. Send 'diagnostics_table.csv' to Khaya (Excel Squad)")
print("2. Send 'cleaned_student_scores.csv' to Celimpilo (Python Squad)")
print("3. Send 'cleaned_student_scores.xlsx' to Khaya for PowerBI")
print("4. Share the 'Data Quality Decisions' section with the team")
print("\n✓ All deliverables ready for handover!\n")
