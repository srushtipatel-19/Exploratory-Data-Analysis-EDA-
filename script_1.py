
# Generate Summary Statistics
print("\n" + "=" * 80)
print("SUMMARY STATISTICS")
print("=" * 80)
print("\nNumeric Features Summary:")
summary_stats = df.describe().round(3)
print(summary_stats)

print("\n\nCategorical Features Summary:")
print("\nSurvived Distribution:")
print(df['Survived'].value_counts())
print("\nPassenger Class Distribution:")
print(df['Pclass'].value_counts().sort_index())
print("\nSex Distribution:")
print(df['Sex'].value_counts())
print("\nEmbarked Distribution:")
print(df['Embarked'].value_counts())

# Save summary statistics to CSV
summary_stats.to_csv('summary_statistics.csv')
print("\n✓ Summary statistics saved to 'summary_statistics.csv'")
