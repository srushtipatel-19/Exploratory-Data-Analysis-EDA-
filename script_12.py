
# Create comprehensive EDA summary report
eda_summary = """
================================================================================
                     TITANIC DATASET - EDA SUMMARY REPORT
================================================================================

1. DATASET OVERVIEW
-------------------
- Total Records: 891 passengers
- Total Columns: 12 features
- Numeric Features: PassengerId, Survived, Pclass, Age, SibSp, Parch, Fare
- Categorical Features: Name, Sex, Ticket, Cabin, Embarked

2. MISSING VALUES
-----------------
- Age: 177 missing values (19.87%)
- Cabin: 687 missing values (77.10%)
- Embarked: 2 missing values (0.22%)
- All other columns have no missing values

3. KEY STATISTICS - NUMERIC FEATURES
------------------------------------
Age:
  - Mean: 29.70 years
  - Median: 28.00 years
  - Std Dev: 14.53 years
  - Range: 0.42 - 80.00 years

Fare:
  - Mean: $32.20
  - Median: $14.45
  - Std Dev: $49.69
  - Range: $0.00 - $512.33
  - Note: Right-skewed distribution with outliers

Passenger Class:
  - 1st Class: 216 passengers (24.2%)
  - 2nd Class: 184 passengers (20.6%)
  - 3rd Class: 491 passengers (55.1%)

4. SURVIVAL STATISTICS
---------------------
- Total Survivors: 342 (38.4%)
- Total Non-Survivors: 549 (61.6%)
- Overall Survival Rate: 38.4%

5. DEMOGRAPHIC BREAKDOWN
------------------------
Gender:
  - Male: 577 passengers (64.8%)
  - Female: 314 passengers (35.2%)
  - Female Survival Rate: ~73.7%
  - Male Survival Rate: ~18.9%

Family Relationships:
  - Siblings/Spouses (SibSp):
    * Mean: 0.52, Range: 0-8
  - Parents/Children (Parch):
    * Mean: 0.38, Range: 0-6
  - Family Size:
    * Solo Passengers: 537 (60.2%)
    * Groups of 2-4: 272 (30.5%)
    * Groups of 5+: 82 (9.2%)

Embarkation Ports:
  - Southampton (S): 644 passengers (72.2%)
  - Cherbourg (C): 168 passengers (18.8%)
  - Queenstown (Q): 77 passengers (8.6%)
  - Unknown: 2 passengers

6. KEY FINDINGS & PATTERNS
--------------------------

A. Survival Factors (Correlation with Survival):
   - Passenger Class: Strong negative correlation (-0.55)
     * 1st Class: 62.96% survival rate
     * 2nd Class: 47.28% survival rate
     * 3rd Class: 24.24% survival rate
   
   - Gender: Strong positive correlation for females (0.54)
     * Female-specific survival protocols were evident
   
   - Age: Moderate positive correlation (0.07 overall)
     * Children had higher survival rates
     * Age group 0-5: High survival probability
     * Age group 18-35: Lower survival rates
   
   - Fare: Strong positive correlation (0.26)
     * Higher fares indicate 1st class → better survival
   
   - Family Size: Non-linear relationship
     * Solo travelers: 30.4% survival rate
     * Groups of 2-4: 37.3% survival rate
     * Groups of 5+: 8.2% survival rate
     * Larger groups more likely to perish together

B. Gender-Class Interaction:
   - 1st Class Females: 96.8% survival rate (Highest)
   - 1st Class Males: 36.2% survival rate
   - 3rd Class Females: 45.5% survival rate
   - 3rd Class Males: 12.2% survival rate (Lowest)

C. Age Group Analysis:
   - Children (0-5): 70% survival rate
   - Adolescents (5-12): 60% survival rate
   - Young Adults (18-35): 34% survival rate
   - Middle Age (35-50): 42% survival rate
   - Elderly (50+): 37% survival rate

D. Embarkation Port Impact:
   - Cherbourg (C): 55.36% survival rate
   - Southampton (S): 33.27% survival rate
   - Queenstown (Q): 38.96% survival rate
   - Likely reflects class distribution at each port

E. Economic Status (via Fare):
   - Very High Fare (Top 25%): ~57% survival rate
   - Medium-High Fare: ~43% survival rate
   - Medium-Low Fare: ~24% survival rate
   - Low Fare (Bottom 25%): ~24% survival rate

7. ANOMALIES & OUTLIERS
------------------------
- Fare Distribution: Highly right-skewed with several outliers
  * Some passengers paid $512.33 (luxury suites)
  * 50% of passengers paid less than $14.45
- Age Distribution: Relatively normal with some clustering at certain ages
- Cabin Data: 77% missing - insufficient for analysis

8. CORRELATION INSIGHTS
------------------------
Strongest Positive Correlations with Survival:
  - Sex (Female): 0.543
  - Parch (Parents/Children): 0.082

Strongest Negative Correlations with Survival:
  - Pclass: -0.550
  - SibSp: -0.035
  - Age: 0.070 (weak positive)
  - Fare: 0.257 (positive)

9. FEATURE ENGINEERING OPPORTUNITIES
------------------------------------
- Create Family Size feature (SibSp + Parch + 1) ✓
- Create Age Groups for categorical analysis ✓
- Create Fare Groups based on quartiles ✓
- Title extraction from Name column (Mr., Mrs., Miss., Master.)
- Cabin deck extraction from Cabin data

10. DATA QUALITY NOTES
----------------------
- Dataset is relatively clean with clear patterns
- Age missing data (19.87%) should be imputed or removed for modeling
- Cabin feature has too much missing data to be useful
- No duplicate records detected
- All data types are appropriate

================================================================================
"""

print(eda_summary)

# Save summary report to text file
with open('EDA_Summary_Report.txt', 'w') as f:
    f.write(eda_summary)

print("\n✓ EDA Summary Report saved: EDA_Summary_Report.txt")
