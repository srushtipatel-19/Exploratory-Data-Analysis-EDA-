
# Quick check of files created
import os
files = [
    'summary_statistics.csv',
    '1_Univariate_Analysis.png',
    '2_Boxplots_Numeric_Features.png',
    '3_Correlation_Heatmap.png',
    '4_Bivariate_Analysis_Survival.png',
    '5_Scatter_Violin_Plots.png',
    '6_Advanced_Bivariate_Analysis.png',
    '7_Pairplot_Numeric_Features.png',
    '8_Distribution_Comparisons.png',
    '9_Missing_Data_Analysis.png',
    '10_Outlier_Analysis.png',
    'EDA_Summary_Report.txt'
]

print("EDA Analysis Complete! Files Created:")
print("="*60)
for i, file in enumerate(files, 1):
    if os.path.exists(file):
        size = os.path.getsize(file) / 1024
        print(f"{i:2d}. {file:<45} ✓ ({size:>6.1f} KB)")
    else:
        print(f"{i:2d}. {file:<45} ✗ NOT FOUND")
print("="*60)
