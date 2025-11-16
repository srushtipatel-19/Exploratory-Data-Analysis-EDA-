
# Create Box Plots for Numeric Features
fig, axes = plt.subplots(2, 3, figsize=(16, 10))
fig.suptitle('Titanic Dataset - Box Plots of Numeric Features', fontsize=16, fontweight='bold')

# Age Boxplot
axes[0, 0].boxplot(df['Age'].dropna(), vert=True)
axes[0, 0].set_ylabel('Age (years)', fontsize=11, fontweight='bold')
axes[0, 0].set_title('Age Distribution', fontsize=12, fontweight='bold')
axes[0, 0].grid(axis='y', alpha=0.3)
axes[0, 0].set_xticklabels(['Age'])

# Fare Boxplot
axes[0, 1].boxplot(df['Fare'], vert=True)
axes[0, 1].set_ylabel('Fare ($)', fontsize=11, fontweight='bold')
axes[0, 1].set_title('Fare Distribution', fontsize=12, fontweight='bold')
axes[0, 1].grid(axis='y', alpha=0.3)
axes[0, 1].set_xticklabels(['Fare'])

# SibSp Boxplot
axes[0, 2].boxplot(df['SibSp'], vert=True)
axes[0, 2].set_ylabel('Count', fontsize=11, fontweight='bold')
axes[0, 2].set_title('Siblings/Spouses Distribution', fontsize=12, fontweight='bold')
axes[0, 2].grid(axis='y', alpha=0.3)
axes[0, 2].set_xticklabels(['SibSp'])

# Parch Boxplot
axes[1, 0].boxplot(df['Parch'], vert=True)
axes[1, 0].set_ylabel('Count', fontsize=11, fontweight='bold')
axes[1, 0].set_title('Parents/Children Distribution', fontsize=12, fontweight='bold')
axes[1, 0].grid(axis='y', alpha=0.3)
axes[1, 0].set_xticklabels(['Parch'])

# Pclass Boxplot
axes[1, 1].boxplot(df['Pclass'], vert=True)
axes[1, 1].set_ylabel('Class', fontsize=11, fontweight='bold')
axes[1, 1].set_title('Passenger Class Distribution', fontsize=12, fontweight='bold')
axes[1, 1].grid(axis='y', alpha=0.3)
axes[1, 1].set_xticklabels(['Pclass'])

# Survived Boxplot
axes[1, 2].boxplot(df['Survived'], vert=True)
axes[1, 2].set_ylabel('Survived (0/1)', fontsize=11, fontweight='bold')
axes[1, 2].set_title('Survival Status', fontsize=12, fontweight='bold')
axes[1, 2].grid(axis='y', alpha=0.3)
axes[1, 2].set_xticklabels(['Survived'])

plt.tight_layout()
plt.savefig('2_Boxplots_Numeric_Features.png', dpi=300, bbox_inches='tight')
print("✓ Box Plots saved: 2_Boxplots_Numeric_Features.png")
plt.close()
