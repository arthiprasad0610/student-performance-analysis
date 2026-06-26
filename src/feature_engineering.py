"""
Feature Engineering Module
Creates derived features for academic analysis.
"""

import pandas as pd
import numpy as np


# Maximum marks configuration
MAX_MARKS = {
    'internal': 50,
    'external': 100,
    'assignment': 20,
    'lab': 25
}
TOTAL_MAX_MARKS = sum(MAX_MARKS.values())  # 195


def calculate_total_marks(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate total marks from all components."""
    df['total_marks'] = (
        df['internal_marks'] + 
        df['external_marks'] + 
        df['assignment_marks'] + 
        df['lab_marks']
    )
    print("✓ Total marks calculated")
    return df


def calculate_percentage(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate percentage based on total marks."""
    df['percentage'] = (df['total_marks'] / TOTAL_MAX_MARKS) * 100
    df['percentage'] = df['percentage'].round(2)
    print("✓ Percentage calculated")
    return df


def assign_grade(percentage: float) -> str:
    """Assign letter grade based on percentage."""
    if percentage >= 90:
        return 'A+'
    elif percentage >= 80:
        return 'A'
    elif percentage >= 70:
        return 'B'
    elif percentage >= 60:
        return 'C'
    elif percentage >= 50:
        return 'D'
    else:
        return 'F'


def calculate_grades(df: pd.DataFrame) -> pd.DataFrame:
    """Assign grades to all students."""
    df['grade'] = df['percentage'].apply(assign_grade)
    print("✓ Grades assigned")
    return df


def determine_result(percentage: float) -> str:
    """Determine pass/fail result."""
    return 'Pass' if percentage >= 40 else 'Fail'


def calculate_results(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate pass/fail results."""
    df['result'] = df['percentage'].apply(determine_result)
    print("✓ Results calculated")
    return df


def categorize_performance(percentage: float) -> str:
    """Categorize student performance level."""
    if percentage >= 85:
        return 'Excellent'
    elif percentage >= 70:
        return 'Good'
    elif percentage >= 55:
        return 'Average'
    else:
        return 'Poor'


def calculate_performance_category(df: pd.DataFrame) -> pd.DataFrame:
    """Assign performance categories."""
    df['performance_category'] = df['percentage'].apply(categorize_performance)
    print("✓ Performance categories assigned")
    return df


def categorize_attendance(attendance: float) -> str:
    """Categorize attendance level."""
    if attendance >= 90:
        return 'Excellent'
    elif attendance >= 75:
        return 'Good'
    elif attendance >= 60:
        return 'Average'
    else:
        return 'Poor'


def calculate_attendance_category(df: pd.DataFrame) -> pd.DataFrame:
    """Assign attendance categories."""
    df['attendance_category'] = df['attendance'].apply(categorize_attendance)
    print("✓ Attendance categories assigned")
    return df


def calculate_component_percentages(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate individual component percentages."""
    df['internal_percentage'] = (df['internal_marks'] / MAX_MARKS['internal'] * 100).round(2)
    df['external_percentage'] = (df['external_marks'] / MAX_MARKS['external'] * 100).round(2)
    df['assignment_percentage'] = (df['assignment_marks'] / MAX_MARKS['assignment'] * 100).round(2)
    df['lab_percentage'] = (df['lab_marks'] / MAX_MARKS['lab'] * 100).round(2)
    print("✓ Component percentages calculated")
    return df


def calculate_rank(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate overall rank based on percentage."""
    df['rank'] = df['percentage'].rank(ascending=False, method='min').astype(int)
    print("✓ Ranks calculated")
    return df


def calculate_department_rank(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate rank within each department."""
    df['department_rank'] = (
        df.groupby('department')['percentage']
        .rank(ascending=False, method='min')
        .astype(int)
    )
    print("✓ Department ranks calculated")
    return df


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """Main function to execute complete feature engineering pipeline."""
    print("\n" + "=" * 60)
    print("STARTING FEATURE ENGINEERING")
    print("=" * 60 + "\n")
    
    df = calculate_total_marks(df)
    df = calculate_percentage(df)
    df = calculate_grades(df)
    df = calculate_results(df)
    df = calculate_performance_category(df)
    df = calculate_attendance_category(df)
    df = calculate_component_percentages(df)
    df = calculate_rank(df)
    df = calculate_department_rank(df)
    
    print("\n" + "=" * 60)
    print("FEATURE ENGINEERING COMPLETE")
    print(f"Added {len(df.columns) - 10} new features")
    print("=" * 60 + "\n")
    
    return df


def display_feature_summary(df: pd.DataFrame) -> None:
    """Display summary of engineered features."""
    print("\n" + "=" * 60)
    print("ENGINEERED FEATURES SUMMARY")
    print("=" * 60)
    
    new_features = [
        'total_marks', 'percentage', 'grade', 'result',
        'performance_category', 'attendance_category',
        'internal_percentage', 'external_percentage',
        'assignment_percentage', 'lab_percentage',
        'rank', 'department_rank'
    ]
    
    for feature in new_features:
        if feature in df.columns:
            if df[feature].dtype in ['int64', 'float64']:
                print(f"\n{feature}:")
                print(f"  Min: {df[feature].min()}")
                print(f"  Max: {df[feature].max()}")
                print(f"  Mean: {df[feature].mean():.2f}")
            else:
                print(f"\n{feature}:")
                print(f"  Unique values: {df[feature].nunique()}")
                print(f"  Distribution: {df[feature].value_counts().to_dict()}")
    
    print("\n" + "=" * 60 + "\n")


if __name__ == "__main__":
    # Test with sample data
    import sys
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    from data_cleaning import clean_data
    import os
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    raw_data_path = os.path.join(project_root, "data", "students_raw.csv")
    df = clean_data(raw_data_path)
    df = engineer_features(df)
    display_feature_summary(df)
    print(df.head())
