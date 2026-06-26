"""
Data Visualization Module
Creates comprehensive visualizations for student performance analysis.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from typing import Optional


class StudentVisualizer:
    """Class for creating student performance visualizations."""
    
    def __init__(self, df: pd.DataFrame, output_dir: str = "output/visualizations"):
        self.df = df
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Set style
        plt.style.use('seaborn-v0_8-whitegrid')
        self.colors = {
            'primary': '#2E86AB',
            'secondary': '#A23B72',
            'success': '#28A745',
            'warning': '#FFC107',
            'danger': '#DC3545',
            'info': '#17A2B8',
            'palette': ['#2E86AB', '#A23B72', '#F18F01', '#28A745', '#6C757D']
        }
    
    def save_figure(self, fig: plt.Figure, filename: str) -> None:
        """Save figure to output directory."""
        filepath = self.output_dir / filename
        fig.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
        plt.close(fig)
        print(f"  ✓ Saved: {filename}")
    
    def create_all_visualizations(self) -> None:
        """Generate all visualizations."""
        print("\n" + "=" * 60)
        print("GENERATING VISUALIZATIONS")
        print("=" * 60 + "\n")
        
        self.plot_department_performance()
        self.plot_students_per_department()
        self.plot_gender_distribution()
        self.plot_grade_distribution()
        self.plot_pass_fail_distribution()
        self.plot_percentage_histogram()
        self.plot_attendance_vs_percentage()
        self.plot_semester_performance()
        self.plot_department_boxplot()
        self.plot_top_students()
        self.plot_correlation_heatmap()
        self.plot_performance_categories()
        self.plot_attendance_categories()
        self.plot_marks_components()
        self.create_dashboard_summary()
        
        print("\n" + "=" * 60)
        print(f"All visualizations saved to: {self.output_dir}")
        print("=" * 60 + "\n")
    
    def plot_department_performance(self) -> None:
        """Bar chart of average percentage by department."""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        dept_avg = self.df.groupby('department')['percentage'].mean().sort_values(ascending=True)
        
        bars = ax.barh(dept_avg.index, dept_avg.values, color=self.colors['primary'])
        
        # Add value labels
        for bar, val in zip(bars, dept_avg.values):
            ax.text(val + 0.5, bar.get_y() + bar.get_height()/2, 
                   f'{val:.1f}%', va='center', fontsize=10)
        
        ax.set_xlabel('Average Percentage', fontsize=12)
        ax.set_ylabel('Department', fontsize=12)
        ax.set_title('Average Performance by Department', fontsize=14, fontweight='bold')
        ax.set_xlim(0, 100)
        
        plt.tight_layout()
        self.save_figure(fig, '01_department_performance.png')
    
    def plot_students_per_department(self) -> None:
        """Bar chart of student count per department."""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        dept_count = self.df['department'].value_counts()
        
        bars = ax.bar(dept_count.index, dept_count.values, color=self.colors['palette'])
        
        # Add value labels
        for bar, val in zip(bars, dept_count.values):
            ax.text(bar.get_x() + bar.get_width()/2, val + 0.2, 
                   str(val), ha='center', va='bottom', fontsize=11)
        
        ax.set_xlabel('Department', fontsize=12)
        ax.set_ylabel('Number of Students', fontsize=12)
        ax.set_title('Students per Department', fontsize=14, fontweight='bold')
        ax.tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        self.save_figure(fig, '02_students_per_department.png')
    
    def plot_gender_distribution(self) -> None:
        """Pie chart of gender distribution."""
        fig, ax = plt.subplots(figsize=(8, 8))
        
        gender_counts = self.df['gender'].value_counts()
        
        colors = [self.colors['primary'], self.colors['secondary']]
        explode = (0.02, 0.02)
        
        wedges, texts, autotexts = ax.pie(
            gender_counts.values,
            labels=gender_counts.index,
            autopct='%1.1f%%',
            colors=colors,
            explode=explode,
            startangle=90,
            textprops={'fontsize': 12}
        )
        
        ax.set_title('Gender Distribution', fontsize=14, fontweight='bold')
        
        # Add legend with counts
        legend_labels = [f'{g}: {c} students' for g, c in gender_counts.items()]
        ax.legend(wedges, legend_labels, loc='lower right', fontsize=10)
        
        plt.tight_layout()
        self.save_figure(fig, '03_gender_distribution.png')
    
    def plot_grade_distribution(self) -> None:
        """Pie chart of grade distribution."""
        fig, ax = plt.subplots(figsize=(8, 8))
        
        grade_order = ['A+', 'A', 'B', 'C', 'D', 'F']
        grade_counts = self.df['grade'].value_counts().reindex(grade_order, fill_value=0)
        
        # Filter out zero grades
        grade_counts = grade_counts[grade_counts > 0]
        
        colors = plt.cm.RdYlGn(np.linspace(0.9, 0.2, len(grade_counts)))
        
        wedges, texts, autotexts = ax.pie(
            grade_counts.values,
            labels=grade_counts.index,
            autopct='%1.1f%%',
            colors=colors,
            startangle=90,
            textprops={'fontsize': 12}
        )
        
        ax.set_title('Grade Distribution', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        self.save_figure(fig, '04_grade_distribution.png')
    
    def plot_pass_fail_distribution(self) -> None:
        """Pie chart of pass/fail distribution."""
        fig, ax = plt.subplots(figsize=(8, 8))
        
        result_counts = self.df['result'].value_counts()
        
        colors = [self.colors['success'], self.colors['danger']]
        explode = (0.03, 0)
        
        wedges, texts, autotexts = ax.pie(
            result_counts.values,
            labels=result_counts.index,
            autopct='%1.1f%%',
            colors=colors,
            explode=explode,
            startangle=90,
            textprops={'fontsize': 12, 'fontweight': 'bold'}
        )
        
        ax.set_title('Pass vs Fail Distribution', fontsize=14, fontweight='bold')
        
        # Add legend with counts
        legend_labels = [f'{r}: {c} students' for r, c in result_counts.items()]
        ax.legend(wedges, legend_labels, loc='lower right', fontsize=10)
        
        plt.tight_layout()
        self.save_figure(fig, '05_pass_fail_distribution.png')
    
    def plot_percentage_histogram(self) -> None:
        """Histogram of student percentages."""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        ax.hist(self.df['percentage'], bins=20, color=self.colors['primary'], 
                edgecolor='white', alpha=0.8)
        
        # Add mean and median lines
        mean_val = self.df['percentage'].mean()
        median_val = self.df['percentage'].median()
        
        ax.axvline(mean_val, color=self.colors['danger'], linestyle='--', 
                  linewidth=2, label=f'Mean: {mean_val:.1f}%')
        ax.axvline(median_val, color=self.colors['warning'], linestyle='--', 
                  linewidth=2, label=f'Median: {median_val:.1f}%')
        
        ax.set_xlabel('Percentage', fontsize=12)
        ax.set_ylabel('Number of Students', fontsize=12)
        ax.set_title('Distribution of Student Percentages', fontsize=14, fontweight='bold')
        ax.legend(loc='upper left', fontsize=10)
        
        plt.tight_layout()
        self.save_figure(fig, '06_percentage_histogram.png')
    
    def plot_attendance_vs_percentage(self) -> None:
        """Scatter plot of attendance vs percentage."""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        scatter = ax.scatter(
            self.df['attendance'], 
            self.df['percentage'],
            c=self.df['percentage'],
            cmap='RdYlGn',
            alpha=0.7,
            s=100,
            edgecolors='white'
        )
        
        # Add trend line
        z = np.polyfit(self.df['attendance'], self.df['percentage'], 1)
        p = np.poly1d(z)
        ax.plot(
            sorted(self.df['attendance']), 
            p(sorted(self.df['attendance'])),
            color=self.colors['danger'], 
            linestyle='--', 
            linewidth=2,
            label='Trend Line'
        )
        
        # Calculate correlation
        corr = self.df['attendance'].corr(self.df['percentage'])
        
        ax.set_xlabel('Attendance (%)', fontsize=12)
        ax.set_ylabel('Percentage', fontsize=12)
        ax.set_title(f'Attendance vs Performance (r = {corr:.3f})', 
                    fontsize=14, fontweight='bold')
        ax.legend(loc='lower right', fontsize=10)
        
        plt.colorbar(scatter, label='Percentage')
        plt.tight_layout()
        self.save_figure(fig, '07_attendance_vs_percentage.png')
    
    def plot_semester_performance(self) -> None:
        """Line graph of semester-wise performance."""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        sem_avg = self.df.groupby('semester')['percentage'].mean()
        
        ax.plot(sem_avg.index, sem_avg.values, marker='o', markersize=10, 
               linewidth=2, color=self.colors['primary'])
        
        # Add value labels
        for x, y in zip(sem_avg.index, sem_avg.values):
            ax.annotate(f'{y:.1f}%', (x, y), textcoords="offset points", 
                       xytext=(0, 10), ha='center', fontsize=10)
        
        ax.set_xlabel('Semester', fontsize=12)
        ax.set_ylabel('Average Percentage', fontsize=12)
        ax.set_title('Semester-wise Performance Trend', fontsize=14, fontweight='bold')
        ax.set_xticks(sem_avg.index)
        ax.set_ylim(0, 100)
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        self.save_figure(fig, '08_semester_performance.png')
    
    def plot_department_boxplot(self) -> None:
        """Box plot of marks distribution by department."""
        fig, ax = plt.subplots(figsize=(12, 6))
        
        departments = self.df['department'].unique()
        data = [self.df[self.df['department'] == dept]['percentage'] for dept in departments]
        
        bp = ax.boxplot(data, patch_artist=True)
        ax.set_xticks(range(1, len(departments) + 1))
        ax.set_xticklabels(departments)
        
        # Color the boxes
        for patch, color in zip(bp['boxes'], self.colors['palette']):
            patch.set_facecolor(color)
            patch.set_alpha(0.7)
        
        ax.set_xlabel('Department', fontsize=12)
        ax.set_ylabel('Percentage', fontsize=12)
        ax.set_title('Percentage Distribution by Department', fontsize=14, fontweight='bold')
        ax.tick_params(axis='x', rotation=45)
        ax.grid(True, axis='y', alpha=0.3)
        
        plt.tight_layout()
        self.save_figure(fig, '09_department_boxplot.png')
    
    def plot_top_students(self) -> None:
        """Horizontal bar chart of top 10 students."""
        fig, ax = plt.subplots(figsize=(10, 8))
        
        top_10 = self.df.nlargest(10, 'percentage')[['student_name', 'percentage', 'department']]
        top_10 = top_10.sort_values('percentage', ascending=True)
        
        colors = plt.cm.Greens(np.linspace(0.4, 0.9, len(top_10)))
        
        bars = ax.barh(range(len(top_10)), top_10['percentage'], color=colors)
        
        # Add student names and departments as labels
        ax.set_yticks(range(len(top_10)))
        labels = [f"{row['student_name']}\n({row['department']})" 
                 for _, row in top_10.iterrows()]
        ax.set_yticklabels(labels, fontsize=9)
        
        # Add value labels
        for bar, val in zip(bars, top_10['percentage']):
            ax.text(val + 0.5, bar.get_y() + bar.get_height()/2, 
                   f'{val:.1f}%', va='center', fontsize=10, fontweight='bold')
        
        ax.set_xlabel('Percentage', fontsize=12)
        ax.set_title('Top 10 Performing Students', fontsize=14, fontweight='bold')
        ax.set_xlim(0, 105)
        
        plt.tight_layout()
        self.save_figure(fig, '10_top_students.png')
    
    def plot_correlation_heatmap(self) -> None:
        """Heatmap of correlations between numeric variables."""
        fig, ax = plt.subplots(figsize=(10, 8))
        
        numeric_cols = [
            'attendance', 'internal_marks', 'external_marks',
            'assignment_marks', 'lab_marks', 'total_marks', 'percentage'
        ]
        
        corr_matrix = self.df[numeric_cols].corr()
        
        mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
        
        sns.heatmap(
            corr_matrix, 
            mask=mask,
            annot=True, 
            fmt='.2f', 
            cmap='RdYlGn',
            center=0,
            square=True,
            linewidths=0.5,
            ax=ax,
            annot_kws={'fontsize': 10}
        )
        
        ax.set_title('Correlation Matrix', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        self.save_figure(fig, '11_correlation_heatmap.png')
    
    def plot_performance_categories(self) -> None:
        """Bar chart of performance category distribution."""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        category_order = ['Excellent', 'Good', 'Average', 'Poor']
        perf_counts = self.df['performance_category'].value_counts().reindex(category_order, fill_value=0)
        
        colors = ['#28A745', '#17A2B8', '#FFC107', '#DC3545']
        
        bars = ax.bar(perf_counts.index, perf_counts.values, color=colors)
        
        # Add value labels
        for bar, val in zip(bars, perf_counts.values):
            ax.text(bar.get_x() + bar.get_width()/2, val + 0.2, 
                   str(val), ha='center', va='bottom', fontsize=11, fontweight='bold')
        
        ax.set_xlabel('Performance Category', fontsize=12)
        ax.set_ylabel('Number of Students', fontsize=12)
        ax.set_title('Student Performance Categories', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        self.save_figure(fig, '12_performance_categories.png')
    
    def plot_attendance_categories(self) -> None:
        """Bar chart of attendance category distribution."""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        category_order = ['Excellent', 'Good', 'Average', 'Poor']
        att_counts = self.df['attendance_category'].value_counts().reindex(category_order, fill_value=0)
        
        colors = ['#28A745', '#17A2B8', '#FFC107', '#DC3545']
        
        bars = ax.bar(att_counts.index, att_counts.values, color=colors)
        
        # Add value labels
        for bar, val in zip(bars, att_counts.values):
            ax.text(bar.get_x() + bar.get_width()/2, val + 0.2, 
                   str(val), ha='center', va='bottom', fontsize=11, fontweight='bold')
        
        ax.set_xlabel('Attendance Category', fontsize=12)
        ax.set_ylabel('Number of Students', fontsize=12)
        ax.set_title('Student Attendance Categories', fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        self.save_figure(fig, '13_attendance_categories.png')
    
    def plot_marks_components(self) -> None:
        """Stacked bar chart showing marks components by department."""
        fig, ax = plt.subplots(figsize=(12, 6))
        
        components = ['internal_marks', 'external_marks', 'assignment_marks', 'lab_marks']
        dept_means = self.df.groupby('department')[components].mean()
        
        bottom = np.zeros(len(dept_means))
        colors = ['#2E86AB', '#A23B72', '#F18F01', '#28A745']
        labels = ['Internal', 'External', 'Assignment', 'Lab']
        
        for component, color, label in zip(components, colors, labels):
            ax.bar(dept_means.index, dept_means[component], bottom=bottom, 
                  label=label, color=color)
            bottom += dept_means[component].values
        
        ax.set_xlabel('Department', fontsize=12)
        ax.set_ylabel('Average Marks', fontsize=12)
        ax.set_title('Marks Components by Department', fontsize=14, fontweight='bold')
        ax.legend(loc='upper right', fontsize=10)
        ax.tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        self.save_figure(fig, '14_marks_components.png')
    
    def create_dashboard_summary(self) -> None:
        """Create a summary dashboard with multiple charts."""
        fig = plt.figure(figsize=(16, 12))
        fig.suptitle('Student Performance Dashboard Summary', 
                    fontsize=16, fontweight='bold', y=1.02)
        
        # Create grid
        gs = fig.add_gridspec(3, 3, hspace=0.4, wspace=0.3)
        
        # 1. KPIs
        ax1 = fig.add_subplot(gs[0, 0])
        kpi_data = [
            ('Total Students', len(self.df)),
            ('Average %', f"{self.df['percentage'].mean():.1f}%"),
            ('Pass Rate', f"{(self.df['result']=='Pass').mean()*100:.1f}%"),
            ('Avg Attendance', f"{self.df['attendance'].mean():.1f}%")
        ]
        ax1.axis('off')
        for i, (label, value) in enumerate(kpi_data):
            ax1.text(0.5, 0.8 - i*0.22, label, ha='center', fontsize=10, color='gray')
            ax1.text(0.5, 0.68 - i*0.22, str(value), ha='center', fontsize=14, 
                    fontweight='bold', color=self.colors['primary'])
        ax1.set_title('Key Metrics', fontweight='bold')
        
        # 2. Department Performance
        ax2 = fig.add_subplot(gs[0, 1:])
        dept_avg = self.df.groupby('department')['percentage'].mean().sort_values()
        ax2.barh(dept_avg.index, dept_avg.values, color=self.colors['primary'])
        ax2.set_xlabel('Average %')
        ax2.set_title('Department Performance', fontweight='bold')
        
        # 3. Grade Distribution
        ax3 = fig.add_subplot(gs[1, 0])
        grade_counts = self.df['grade'].value_counts()
        colors_grade = plt.cm.RdYlGn(np.linspace(0.9, 0.2, len(grade_counts)))
        ax3.pie(grade_counts, labels=grade_counts.index, autopct='%1.0f%%', 
               colors=colors_grade, textprops={'fontsize': 8})
        ax3.set_title('Grade Distribution', fontweight='bold')
        
        # 4. Pass/Fail
        ax4 = fig.add_subplot(gs[1, 1])
        result_counts = self.df['result'].value_counts()
        ax4.pie(result_counts, labels=result_counts.index, autopct='%1.0f%%',
               colors=[self.colors['success'], self.colors['danger']],
               textprops={'fontsize': 9})
        ax4.set_title('Pass vs Fail', fontweight='bold')
        
        # 5. Gender Distribution
        ax5 = fig.add_subplot(gs[1, 2])
        gender_counts = self.df['gender'].value_counts()
        ax5.pie(gender_counts, labels=gender_counts.index, autopct='%1.0f%%',
               colors=[self.colors['primary'], self.colors['secondary']],
               textprops={'fontsize': 9})
        ax5.set_title('Gender Distribution', fontweight='bold')
        
        # 6. Semester Trend
        ax6 = fig.add_subplot(gs[2, :2])
        sem_avg = self.df.groupby('semester')['percentage'].mean()
        ax6.plot(sem_avg.index, sem_avg.values, marker='o', linewidth=2, 
                color=self.colors['primary'])
        ax6.set_xlabel('Semester')
        ax6.set_ylabel('Average %')
        ax6.set_title('Semester Performance Trend', fontweight='bold')
        ax6.grid(True, alpha=0.3)
        
        # 7. Performance Categories
        ax7 = fig.add_subplot(gs[2, 2])
        perf_counts = self.df['performance_category'].value_counts()
        colors_perf = ['#28A745', '#17A2B8', '#FFC107', '#DC3545']
        perf_order = ['Excellent', 'Good', 'Average', 'Poor']
        perf_counts = perf_counts.reindex(perf_order, fill_value=0)
        ax7.bar(perf_counts.index, perf_counts.values, color=colors_perf)
        ax7.set_ylabel('Count')
        ax7.set_title('Performance Categories', fontweight='bold')
        ax7.tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        self.save_figure(fig, '15_dashboard_summary.png')


def create_visualizations(df: pd.DataFrame, output_dir: str = "output/visualizations") -> None:
    """Main function to create all visualizations."""
    visualizer = StudentVisualizer(df, output_dir)
    visualizer.create_all_visualizations()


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
    create_visualizations(df)
