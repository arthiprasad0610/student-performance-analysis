"""
Data Cleaning Module
Handles loading, validation, and cleaning of raw student data.
"""

import pandas as pd
import numpy as np
from typing import Tuple


def load_data(filepath: str) -> pd.DataFrame:
    """Load raw student data from CSV file."""
    try:
        df = pd.read_csv(filepath)
        print(f"✓ Data loaded successfully: {len(df)} records")
        return df
    except FileNotFoundError:
        raise FileNotFoundError(f"Data file not found: {filepath}")
    except Exception as e:
        raise Exception(f"Error loading data: {e}")


def inspect_data(df: pd.DataFrame) -> dict:
    """Generate initial data inspection report."""
    report = {
        "total_records": len(df),
        "total_columns": len(df.columns),
        "columns": list(df.columns),
        "data_types": df.dtypes.to_dict(),
        "missing_values": df.isnull().sum().to_dict(),
        "duplicates": df.duplicated().sum()
    }
    return report


def print_inspection_report(report: dict) -> None:
    """Display formatted inspection report."""
    print("\n" + "=" * 60)
    print("DATA INSPECTION REPORT")
    print("=" * 60)
    print(f"Total Records: {report['total_records']}")
    print(f"Total Columns: {report['total_columns']}")
    print(f"Duplicate Records: {report['duplicates']}")
    print("\nColumn Details:")
    print("-" * 40)
    
    for col in report['columns']:
        dtype = report['data_types'][col]
        missing = report['missing_values'][col]
        print(f"  {col}: {dtype} (Missing: {missing})")
    print("=" * 60 + "\n")


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """Standardize column names to snake_case."""
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(' ', '_')
        .str.replace('-', '_')
    )
    if 'name' in df.columns:
        df = df.rename(columns={'name': 'student_name'})
    print("✓ Column names standardized")
    return df


def remove_duplicates(df: pd.DataFrame) -> Tuple[pd.DataFrame, int]:
    """Remove duplicate records based on Student ID."""
    initial_count = len(df)
    df = df.drop_duplicates(subset=['student_id'], keep='first')
    removed = initial_count - len(df)
    
    if removed > 0:
        print(f"✓ Removed {removed} duplicate records")
    else:
        print("✓ No duplicates found")
    
    return df, removed


def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """Handle missing values in the dataset."""
    # Check for missing values
    missing = df.isnull().sum()
    total_missing = missing.sum()
    
    if total_missing == 0:
        print("✓ No missing values found")
        return df
    
    print(f"⚠ Found {total_missing} missing values")
    
    # Fill numeric columns with median
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        if df[col].isnull().any():
            median_val = df[col].median()
            df[col] = df[col].fillna(median_val)
            print(f"  - Filled {col} with median: {median_val}")
    
    # Fill categorical columns with mode
    categorical_cols = df.select_dtypes(include=['object']).columns
    for col in categorical_cols:
        if df[col].isnull().any():
            mode_val = df[col].mode()[0]
            df[col] = df[col].fillna(mode_val)
            print(f"  - Filled {col} with mode: {mode_val}")
    
    print("✓ Missing values handled")
    return df


def validate_data_types(df: pd.DataFrame) -> pd.DataFrame:
    """Ensure correct data types for all columns."""
    # Define expected types
    type_mappings = {
        'student_id': 'string',
        'student_name': 'string',
        'gender': 'string',
        'department': 'string',
        'semester': 'int64',
        'attendance': 'float64',
        'internal_marks': 'float64',
        'external_marks': 'float64',
        'assignment_marks': 'float64',
        'lab_marks': 'float64'
    }
    
    for col, dtype in type_mappings.items():
        if col in df.columns:
            try:
                if dtype == 'string':
                    df[col] = df[col].astype(str)
                else:
                    df[col] = df[col].astype(dtype)
            except Exception as e:
                print(f"⚠ Could not convert {col} to {dtype}: {e}")
    
    print("✓ Data types validated")
    return df


def validate_data_ranges(df: pd.DataFrame) -> pd.DataFrame:
    """Validate that values are within expected ranges."""
    # Attendance: 0-100
    df['attendance'] = df['attendance'].clip(0, 100)
    
    # Marks: non-negative
    mark_columns = ['internal_marks', 'external_marks', 'assignment_marks', 'lab_marks']
    for col in mark_columns:
        if col in df.columns:
            df[col] = df[col].clip(lower=0)
    
    # Semester: 1-8
    df['semester'] = df['semester'].clip(1, 8)
    
    print("✓ Data ranges validated")
    return df


def clean_data(filepath: str) -> pd.DataFrame:
    """Main function to execute complete data cleaning pipeline."""
    print("\n" + "=" * 60)
    print("STARTING DATA CLEANING PIPELINE")
    print("=" * 60 + "\n")
    
    # Load data
    df = load_data(filepath)
    
    # Inspect raw data
    report = inspect_data(df)
    print_inspection_report(report)
    
    # Execute cleaning steps
    df = clean_column_names(df)
    df, duplicates_removed = remove_duplicates(df)
    df = handle_missing_values(df)
    df = validate_data_types(df)
    df = validate_data_ranges(df)
    
    # Reset index
    df = df.reset_index(drop=True)
    
    print("\n" + "=" * 60)
    print("DATA CLEANING COMPLETE")
    print(f"Final dataset: {len(df)} records, {len(df.columns)} columns")
    print("=" * 60 + "\n")
    
    return df


if __name__ == "__main__":
    # Test the module
    import sys
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    import os
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    raw_data_path = os.path.join(project_root, "data", "students_raw.csv")
    df = clean_data(raw_data_path)
    print(df.head())
