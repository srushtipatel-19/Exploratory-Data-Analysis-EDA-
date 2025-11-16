
import shutil
import os
import zipfile

# Create a new, simpler zip file
zip_filename = 'Titanic_EDA_Analysis.zip'

created_files = [
    'summary_statistics.csv',
    'correlation_matrix.csv',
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

print("Creating ZIP archive...")
try:
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for file in created_files:
            if os.path.exists(file):
                zipf.write(file)
                print(f"  ✓ Added: {file}")
    
    if os.path.exists(zip_filename):
        zip_size = os.path.getsize(zip_filename) / (1024 * 1024)
        print(f"\n{'='*70}")
        print(f"✓ ZIP ARCHIVE CREATED SUCCESSFULLY!")
        print(f"  Filename: {zip_filename}")
        print(f"  Size: {zip_size:.2f} MB")
        print(f"  Total files: {len([f for f in created_files if os.path.exists(f)])}")
        print(f"{'='*70}")
    else:
        print("Error: ZIP file was not created")
except Exception as e:
    print(f"Error: {str(e)}")
