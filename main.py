"""
Student Performance Analysis Dashboard
Main execution script that runs the complete analytics pipeline.
"""

import os
import sys
from pathlib import Path
import warnings

# Configure stdout to support UTF-8 encoding for printing emojis on Windows consoles
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

# Suppress Matplotlib tight_layout UserWarnings to keep stdout clean
warnings.filterwarnings("ignore", category=UserWarning, message=".*tight_layout.*")

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from data_cleaning import clean_data
from feature_engineering import engineer_features, display_feature_summary
from exploratory_analysis import perform_eda
from visualizations import create_visualizations


def main():
    """Execute the complete student performance analysis pipeline."""
    
    print("\n" + "=" * 70)
    print("STUDENT PERFORMANCE ANALYSIS DASHBOARD")
    print("=" * 70)
    print("\nStarting complete analytics pipeline...\n")
    
    # Define paths relative to the script directory
    base_dir = Path(__file__).parent.resolve()
    data_path = str(base_dir / "data" / "students_raw.csv")
    output_path = str(base_dir / "output" / "students_cleaned.csv")
    viz_path = str(base_dir / "output" / "visualizations")
    
    # Create output directory
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    os.makedirs(viz_path, exist_ok=True)
    
    # ============================================================
    # STEP 1: Data Cleaning
    # ============================================================
    print("\n📁 STEP 1: DATA CLEANING")
    print("-" * 50)
    df = clean_data(data_path)
    
    # ============================================================
    # STEP 2: Feature Engineering
    # ============================================================
    print("\n🔧 STEP 2: FEATURE ENGINEERING")
    print("-" * 50)
    df = engineer_features(df)
    display_feature_summary(df)
    
    # ============================================================
    # STEP 3: Save Cleaned Dataset
    # ============================================================
    print("\n💾 STEP 3: SAVING CLEANED DATASET")
    print("-" * 50)
    df.to_csv(output_path, index=False)
    print(f"✓ Cleaned dataset saved to: {output_path}")
    print(f"  - Total records: {len(df)}")
    print(f"  - Total columns: {len(df.columns)}")
    
    # Display column list
    print("\n  Columns in cleaned dataset:")
    for i, col in enumerate(df.columns, 1):
        print(f"    {i:2}. {col}")
    
    # ============================================================
    # STEP 4: Exploratory Data Analysis
    # ============================================================
    print("\n📊 STEP 4: EXPLORATORY DATA ANALYSIS")
    print("-" * 50)
    analysis_results = perform_eda(df)
    
    # ============================================================
    # STEP 5: Data Visualization
    # ============================================================
    print("\n📈 STEP 5: DATA VISUALIZATION")
    print("-" * 50)
    create_visualizations(df, viz_path)
    
    # ============================================================
    # STEP 6: Summary
    # ============================================================
    print("\n" + "=" * 70)
    print("PIPELINE COMPLETE")
    print("=" * 70)
    
    print("\n📁 Output Files:")
    print(f"  • Cleaned Dataset: {output_path}")
    print(f"  • Visualizations: {viz_path}/")
    
    print("\n📊 Quick Stats:")
    print(f"  • Total Students Analyzed: {len(df)}")
    print(f"  • Average Percentage: {df['percentage'].mean():.2f}%")
    print(f"  • Pass Rate: {(df['result']=='Pass').sum()/len(df)*100:.1f}%")
    print(f"  • Top Performer: {df.loc[df['percentage'].idxmax(), 'student_name']}")
    
    print("\n✅ Ready for Power BI import!")
    print("   Import 'output/students_cleaned.csv' into Power BI")
    print("   to create your interactive dashboard.\n")
    
    return df, analysis_results


if __name__ == "__main__":
    df, results = main()
