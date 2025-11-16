
import shutil
import os

# List all files created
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

# Check if all files exist
print("Files available for packaging:")
for i, file in enumerate(created_files, 1):
    if os.path.exists(file):
        size = os.path.getsize(file) / 1024
        print(f"{i}. {file:<50} ✓ ({size:.1f} KB)")
    else:
        print(f"{i}. {file:<50} ✗ (NOT FOUND)")

# Create zip file
zip_filename = 'Titanic_EDA_Analysis.zip'
try:
    # Remove existing zip if it exists
    if os.path.exists(zip_filename):
        os.remove(zip_filename)
    
    # Create zip archive
    shutil.make_archive('Titanic_EDA_Analysis', 'zip')
    
    # Add all files to zip
    with shutil.ZipFile(zip_filename, 'a') as zipf:
        for file in created_files:
            if os.path.exists(file):
                zipf.write(file)
    
    zip_size = os.path.getsize(zip_filename) / (1024 * 1024)
    print(f"\n{'='*70}")
    print(f"✓ ZIP file created successfully: {zip_filename}")
    print(f"✓ File size: {zip_size:.2f} MB")
    print(f"✓ Total files included: {sum(1 for f in created_files if os.path.exists(f))}")
    print(f"{'='*70}")
    
except Exception as e:
    print(f"Error creating zip file: {str(e)}")

# Also create a README file to include in the zip
readme_content = """TITANIC DATASET - EXPLORATORY DATA ANALYSIS (EDA)
====================================================

This package contains a comprehensive Exploratory Data Analysis of the Titanic dataset.

CONTENTS:
---------

📊 VISUALIZATIONS:
1. 1_Univariate_Analysis.png - Distribution analysis of all numeric and categorical features
2. 2_Boxplots_Numeric_Features.png - Box plots showing quartiles and outliers
3. 3_Correlation_Heatmap.png - Correlation matrix heatmap of numeric features
4. 4_Bivariate_Analysis_Survival.png - Analysis of survival vs other features
5. 5_Scatter_Violin_Plots.png - Scatter and violin plots for feature relationships
6. 6_Advanced_Bivariate_Analysis.png - Interaction effects and advanced relationships
7. 7_Pairplot_Numeric_Features.png - Pairplot matrix for all numeric features
8. 8_Distribution_Comparisons.png - Comparison of distributions by survival status
9. 9_Missing_Data_Analysis.png - Missing data visualization and quality assessment
10. 10_Outlier_Analysis.png - Outlier detection and analysis

📁 DATA FILES:
1. summary_statistics.csv - Descriptive statistics for all numeric features
2. correlation_matrix.csv - Correlation coefficients between numeric features

📄 REPORTS:
1. EDA_Summary_Report.txt - Comprehensive text report of all findings

KEY FINDINGS:
-------------
✓ 38.4% overall survival rate
✓ Strong gender bias: 73.7% female vs 18.9% male survival rate
✓ Passenger class strongly impacts survival (1st: 63%, 3rd: 24%)
✓ Children had 70% survival rate
✓ Larger family groups had lower survival rates
✓ Higher fares correlated with better survival chances
✓ Age: 177 missing values (19.87%)
✓ Cabin: 687 missing values (77.10%)

RECOMMENDATIONS FOR NEXT STEPS:
-------------------------------
1. Data Preprocessing:
   - Impute missing Age values (mean/median or KNN)
   - Drop or handle Cabin feature (too sparse)
   - Handle 2 missing Embarked values

2. Feature Engineering:
   - Extract title from Name (Mr., Mrs., Miss., Master.)
   - Create age groups (child, adolescent, adult, senior)
   - Create fare groups by quartiles
   - Create family size features

3. Model Building:
   - Use features: Pclass, Sex, Age, Fare, Family Size
   - Try classification models: Logistic Regression, Decision Tree, Random Forest
   - Perform cross-validation for robustness

4. Additional Analysis:
   - Test statistical significance of relationships
   - Explore multicollinearity
   - Create interaction features for important relationships

DATASET OVERVIEW:
----------------
- Total Records: 891 passengers
- Total Columns: 12 features
- Numeric Features: PassengerId, Survived, Pclass, Age, SibSp, Parch, Fare
- Categorical Features: Name, Sex, Ticket, Cabin, Embarked
- Target Variable: Survived (0 = Did Not Survive, 1 = Survived)

Generated: November 2025
Analysis Tool: Python (Pandas, Matplotlib, Seaborn)
"""

with open('README.txt', 'w') as f:
    f.write(readme_content)

print("\n✓ README.txt created")

# Add README to the zip
try:
    with shutil.ZipFile(zip_filename, 'a') as zipf:
        zipf.write('README.txt')
    print("✓ README.txt added to zip")
except Exception as e:
    print(f"Warning: Could not add README to zip: {str(e)}")

print(f"\n✓ All files ready for download: {zip_filename}")
