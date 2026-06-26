"""
Exploratory Data Analysis Module
Performs comprehensive analysis on student performance data.
"""

import pandas as pd
import numpy as np
from typing import Dict, Any


class StudentAnalyzer:
    """Class for performing exploratory data analysis on student data."""
    
    def __init__(self, df: pd.DataFrame):
        self.df = df
        self.analysis_results = {}
    
    def run_all_analyses(self) -> Dict[str, Any]:
        """Execute all analysis functions and return results."""
        print("\n" + "=" * 60)
        print("EXPLORATORY DATA ANALYSIS")
        print("=" * 60 + "\n")
        
        self.analysis_results = {
            'overview': self.analyze_overview(),
            'student': self.analyze_students(),
            'department': self.analyze_departments(),
            'gender': self.analyze_gender(),
            'semester': self.analyze_semesters(),
            'attendance': self.analyze_attendance(),
            'grades': self.analyze_grades(),
            'results': self.analyze_results(),
            'correlation': self.analyze_correlations(),
            'performance': self.analyze_performance_categories()
        }
        
        return self.analysis_results
    
    def analyze_overview(self) -> Dict[str, Any]:
        """Generate dataset overview statistics."""
        print("Analyzing: Overview Statistics")
        
        return {
            'total_students': len(self.df),
            'total_departments': self.df['department'].nunique(),
            'total_semesters': self.df['semester'].nunique(),
            'departments_list': self.df['department'].unique().tolist(),
            'date_range': f"Semester 1 to {self.df['semester'].max()}"
        }
    
    def analyze_students(self) -> Dict[str, Any]:
        """Analyze individual student performance."""
        print("Analyzing: Student Performance")
        
        # Top performers
        top_10 = self.df.nlargest(10, 'percentage')[
            ['student_id', 'student_name', 'department', 'percentage', 'grade', 'rank']
        ].to_dict('records')
        
        # Bottom performers
        bottom_10 = self.df.nsmallest(10, 'percentage')[
            ['student_id', 'student_name', 'department', 'percentage', 'grade', 'rank']
        ].to_dict('records')
        
        # Highest scorer
        highest = self.df.loc[self.df['percentage'].idxmax()]
        
        # Lowest scorer
        lowest = self.df.loc[self.df['percentage'].idxmin()]
        
        return {
            'highest_scorer': {
                'name': highest['student_name'],
                'department': highest['department'],
                'percentage': highest['percentage'],
                'total_marks': highest['total_marks']
            },
            'lowest_scorer': {
                'name': lowest['student_name'],
                'department': lowest['department'],
                'percentage': lowest['percentage'],
                'total_marks': lowest['total_marks']
            },
            'top_10_students': top_10,
            'bottom_10_students': bottom_10,
            'average_percentage': round(self.df['percentage'].mean(), 2),
            'median_percentage': round(self.df['percentage'].median(), 2),
            'std_percentage': round(self.df['percentage'].std(), 2)
        }
    
    def analyze_departments(self) -> Dict[str, Any]:
        """Analyze department-wise performance."""
        print("Analyzing: Department Performance")
        
        dept_stats = self.df.groupby('department').agg({
            'student_id': 'count',
            'percentage': ['mean', 'median', 'std', 'min', 'max'],
            'total_marks': 'mean',
            'attendance': 'mean'
        }).round(2)
        
        dept_stats.columns = [
            'student_count', 'avg_percentage', 'median_percentage',
            'std_percentage', 'min_percentage', 'max_percentage',
            'avg_total_marks', 'avg_attendance'
        ]
        dept_stats = dept_stats.reset_index()
        
        # Pass rate by department
        pass_rate = (
            self.df.groupby('department')['result']
            .apply(lambda x: (x == 'Pass').sum() / len(x) * 100)
            .round(2)
        )
        dept_stats['pass_rate'] = dept_stats['department'].map(pass_rate)
        
        # Best and worst departments
        best_dept = dept_stats.loc[dept_stats['avg_percentage'].idxmax()]
        worst_dept = dept_stats.loc[dept_stats['avg_percentage'].idxmin()]
        
        return {
            'department_statistics': dept_stats.to_dict('records'),
            'students_per_department': self.df['department'].value_counts().to_dict(),
            'best_department': {
                'name': best_dept['department'],
                'avg_percentage': best_dept['avg_percentage'],
                'pass_rate': best_dept['pass_rate']
            },
            'worst_department': {
                'name': worst_dept['department'],
                'avg_percentage': worst_dept['avg_percentage'],
                'pass_rate': worst_dept['pass_rate']
            }
        }
    
    def analyze_gender(self) -> Dict[str, Any]:
        """Analyze gender-wise performance."""
        print("Analyzing: Gender Distribution")
        
        gender_stats = self.df.groupby('gender').agg({
            'student_id': 'count',
            'percentage': ['mean', 'median', 'std'],
            'attendance': 'mean'
        }).round(2)
        
        gender_stats.columns = [
            'count', 'avg_percentage', 'median_percentage',
            'std_percentage', 'avg_attendance'
        ]
        gender_stats = gender_stats.reset_index()
        
        # Pass rate by gender
        pass_rate = (
            self.df.groupby('gender')['result']
            .apply(lambda x: (x == 'Pass').sum() / len(x) * 100)
            .round(2)
        )
        gender_stats['pass_rate'] = gender_stats['gender'].map(pass_rate)
        
        return {
            'gender_distribution': self.df['gender'].value_counts().to_dict(),
            'gender_statistics': gender_stats.to_dict('records'),
            'male_count': len(self.df[self.df['gender'] == 'Male']),
            'female_count': len(self.df[self.df['gender'] == 'Female'])
        }
    
    def analyze_semesters(self) -> Dict[str, Any]:
        """Analyze semester-wise performance."""
        print("Analyzing: Semester Performance")
        
        sem_stats = self.df.groupby('semester').agg({
            'student_id': 'count',
            'percentage': ['mean', 'median', 'min', 'max'],
            'attendance': 'mean'
        }).round(2)
        
        sem_stats.columns = [
            'student_count', 'avg_percentage', 'median_percentage',
            'min_percentage', 'max_percentage', 'avg_attendance'
        ]
        sem_stats = sem_stats.reset_index()
        
        # Pass rate by semester
        pass_rate = (
            self.df.groupby('semester')['result']
            .apply(lambda x: (x == 'Pass').sum() / len(x) * 100)
            .round(2)
        )
        sem_stats['pass_rate'] = sem_stats['semester'].map(pass_rate)
        
        # Best and worst semesters
        best_sem = sem_stats.loc[sem_stats['avg_percentage'].idxmax()]
        worst_sem = sem_stats.loc[sem_stats['avg_percentage'].idxmin()]
        
        return {
            'semester_statistics': sem_stats.to_dict('records'),
            'students_per_semester': self.df['semester'].value_counts().sort_index().to_dict(),
            'best_semester': int(best_sem['semester']),
            'worst_semester': int(worst_sem['semester'])
        }
    
    def analyze_attendance(self) -> Dict[str, Any]:
        """Analyze attendance patterns and impact."""
        print("Analyzing: Attendance Patterns")
        
        attendance_stats = {
            'average_attendance': round(self.df['attendance'].mean(), 2),
            'median_attendance': round(self.df['attendance'].median(), 2),
            'min_attendance': round(self.df['attendance'].min(), 2),
            'max_attendance': round(self.df['attendance'].max(), 2),
            'std_attendance': round(self.df['attendance'].std(), 2)
        }
        
        # Attendance thresholds
        attendance_stats['above_90'] = len(self.df[self.df['attendance'] >= 90])
        attendance_stats['between_75_90'] = len(
            self.df[(self.df['attendance'] >= 75) & (self.df['attendance'] < 90)]
        )
        attendance_stats['between_60_75'] = len(
            self.df[(self.df['attendance'] >= 60) & (self.df['attendance'] < 75)]
        )
        attendance_stats['below_60'] = len(self.df[self.df['attendance'] < 60])
        
        # Attendance category distribution
        attendance_stats['category_distribution'] = (
            self.df['attendance_category'].value_counts().to_dict()
        )
        
        # Correlation with performance
        attendance_stats['correlation_with_percentage'] = round(
            self.df['attendance'].corr(self.df['percentage']), 4
        )
        
        # Average marks by attendance category
        avg_by_category = (
            self.df.groupby('attendance_category')['percentage']
            .mean()
            .round(2)
            .to_dict()
        )
        attendance_stats['avg_percentage_by_category'] = avg_by_category
        
        return attendance_stats
    
    def analyze_grades(self) -> Dict[str, Any]:
        """Analyze grade distribution."""
        print("Analyzing: Grade Distribution")
        
        grade_distribution = self.df['grade'].value_counts().to_dict()
        
        # Grade by department
        grade_by_dept = (
            self.df.groupby(['department', 'grade'])
            .size()
            .unstack(fill_value=0)
            .to_dict()
        )
        
        # Grade percentages
        total = len(self.df)
        grade_percentages = {
            grade: round(count / total * 100, 2)
            for grade, count in grade_distribution.items()
        }
        
        return {
            'grade_distribution': grade_distribution,
            'grade_percentages': grade_percentages,
            'grade_by_department': grade_by_dept
        }
    
    def analyze_results(self) -> Dict[str, Any]:
        """Analyze pass/fail results."""
        print("Analyzing: Pass/Fail Results")
        
        result_distribution = self.df['result'].value_counts().to_dict()
        total = len(self.df)
        
        pass_count = result_distribution.get('Pass', 0)
        fail_count = result_distribution.get('Fail', 0)
        
        return {
            'pass_count': pass_count,
            'fail_count': fail_count,
            'pass_percentage': round(pass_count / total * 100, 2),
            'fail_percentage': round(fail_count / total * 100, 2),
            'result_by_department': (
                self.df.groupby(['department', 'result'])
                .size()
                .unstack(fill_value=0)
                .to_dict()
            )
        }
    
    def analyze_correlations(self) -> Dict[str, Any]:
        """Analyze correlations between numeric variables."""
        print("Analyzing: Correlations")
        
        numeric_cols = [
            'attendance', 'internal_marks', 'external_marks',
            'assignment_marks', 'lab_marks', 'total_marks', 'percentage'
        ]
        
        correlation_matrix = self.df[numeric_cols].corr().round(4)
        
        # Key correlations with percentage
        key_correlations = correlation_matrix['percentage'].drop('percentage').to_dict()
        
        # Strongest predictor
        strongest = max(key_correlations.items(), key=lambda x: abs(x[1]))
        
        return {
            'correlation_matrix': correlation_matrix.to_dict(),
            'correlations_with_percentage': key_correlations,
            'strongest_predictor': {
                'variable': strongest[0],
                'correlation': strongest[1]
            }
        }
    
    def analyze_performance_categories(self) -> Dict[str, Any]:
        """Analyze performance category distribution."""
        print("Analyzing: Performance Categories")
        
        perf_distribution = self.df['performance_category'].value_counts().to_dict()
        
        # By department
        perf_by_dept = (
            self.df.groupby(['department', 'performance_category'])
            .size()
            .unstack(fill_value=0)
            .to_dict()
        )
        
        return {
            'distribution': perf_distribution,
            'by_department': perf_by_dept
        }
    
    def print_summary_report(self) -> None:
        """Print formatted summary of all analyses."""
        if not self.analysis_results:
            print("No analysis results available. Run run_all_analyses() first.")
            return
        
        print("\n" + "=" * 70)
        print("STUDENT PERFORMANCE ANALYSIS SUMMARY REPORT")
        print("=" * 70)
        
        # Overview
        print("\n📊 DATASET OVERVIEW")
        print("-" * 40)
        overview = self.analysis_results['overview']
        print(f"  Total Students: {overview['total_students']}")
        print(f"  Departments: {', '.join(overview['departments_list'])}")
        print(f"  Semesters: {overview['total_semesters']}")
        
        # Top Performers
        print("\n🏆 TOP PERFORMERS")
        print("-" * 40)
        student = self.analysis_results['student']
        print(f"  Highest Scorer: {student['highest_scorer']['name']}")
        print(f"    Department: {student['highest_scorer']['department']}")
        print(f"    Percentage: {student['highest_scorer']['percentage']}%")
        
        print(f"\n  Lowest Scorer: {student['lowest_scorer']['name']}")
        print(f"    Department: {student['lowest_scorer']['department']}")
        print(f"    Percentage: {student['lowest_scorer']['percentage']}%")
        
        print(f"\n  Class Average: {student['average_percentage']}%")
        print(f"  Median: {student['median_percentage']}%")
        print(f"  Standard Deviation: {student['std_percentage']}")
        
        # Department Analysis
        print("\n🏛️ DEPARTMENT PERFORMANCE")
        print("-" * 40)
        dept = self.analysis_results['department']
        print(f"  Best Department: {dept['best_department']['name']}")
        print(f"    Average: {dept['best_department']['avg_percentage']}%")
        print(f"    Pass Rate: {dept['best_department']['pass_rate']}%")
        
        print(f"\n  Needs Improvement: {dept['worst_department']['name']}")
        print(f"    Average: {dept['worst_department']['avg_percentage']}%")
        print(f"    Pass Rate: {dept['worst_department']['pass_rate']}%")
        
        # Gender Analysis
        print("\n👥 GENDER DISTRIBUTION")
        print("-" * 40)
        gender = self.analysis_results['gender']
        print(f"  Male Students: {gender['male_count']}")
        print(f"  Female Students: {gender['female_count']}")
        
        # Attendance
        print("\n📅 ATTENDANCE ANALYSIS")
        print("-" * 40)
        attendance = self.analysis_results['attendance']
        print(f"  Average Attendance: {attendance['average_attendance']}%")
        print(f"  Students above 90%: {attendance['above_90']}")
        print(f"  Students below 60%: {attendance['below_60']}")
        print(f"  Correlation with Performance: {attendance['correlation_with_percentage']}")
        
        # Results
        print("\n✅ PASS/FAIL ANALYSIS")
        print("-" * 40)
        results = self.analysis_results['results']
        print(f"  Pass Rate: {results['pass_percentage']}%")
        print(f"  Fail Rate: {results['fail_percentage']}%")
        print(f"  Total Pass: {results['pass_count']}")
        print(f"  Total Fail: {results['fail_count']}")
        
        # Grades
        print("\n📝 GRADE DISTRIBUTION")
        print("-" * 40)
        grades = self.analysis_results['grades']
        for grade, count in sorted(grades['grade_distribution'].items()):
            pct = grades['grade_percentages'][grade]
            print(f"  Grade {grade}: {count} students ({pct}%)")
        
        print("\n" + "=" * 70)
        print("END OF REPORT")
        print("=" * 70 + "\n")


def perform_eda(df: pd.DataFrame) -> Dict[str, Any]:
    """Main function to perform exploratory data analysis."""
    analyzer = StudentAnalyzer(df)
    results = analyzer.run_all_analyses()
    analyzer.print_summary_report()
    return results


if __name__ == "__main__":
    import sys
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    from data_cleaning import clean_data
    from feature_engineering import engineer_features
    import os
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    raw_data_path = os.path.join(project_root, "data", "students_raw.csv")
    df = clean_data(raw_data_path)
    df = engineer_features(df)
    results = perform_eda(df)
