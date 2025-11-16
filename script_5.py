
# Bivariate Analysis - Survival by different features
fig = plt.figure(figsize=(18, 12))

# 1. Survival by Sex
ax1 = plt.subplot(2, 3, 1)
survival_by_sex = pd.crosstab(df['Sex'], df['Survived'], normalize='index') * 100
survival_by_sex.plot(kind='bar', ax=ax1, color=['#d62728', '#2ca02c'], edgecolor='black', linewidth=1.5)
ax1.set_title('Survival Rate by Gender', fontsize=12, fontweight='bold')
ax1.set_ylabel('Percentage (%)', fontsize=11, fontweight='bold')
ax1.set_xlabel('Gender', fontsize=11, fontweight='bold')
ax1.legend(['Did Not Survive', 'Survived'])
ax1.set_xticklabels(['Female', 'Male'], rotation=0)
ax1.grid(axis='y', alpha=0.3)

# 2. Survival by Pclass
ax2 = plt.subplot(2, 3, 2)
survival_by_pclass = pd.crosstab(df['Pclass'], df['Survived'], normalize='index') * 100
survival_by_pclass.plot(kind='bar', ax=ax2, color=['#d62728', '#2ca02c'], edgecolor='black', linewidth=1.5)
ax2.set_title('Survival Rate by Passenger Class', fontsize=12, fontweight='bold')
ax2.set_ylabel('Percentage (%)', fontsize=11, fontweight='bold')
ax2.set_xlabel('Passenger Class', fontsize=11, fontweight='bold')
ax2.legend(['Did Not Survive', 'Survived'])
ax2.set_xticklabels(['1st Class', '2nd Class', '3rd Class'], rotation=0)
ax2.grid(axis='y', alpha=0.3)

# 3. Survival by Embarked Port
ax3 = plt.subplot(2, 3, 3)
survival_by_embarked = pd.crosstab(df['Embarked'], df['Survived'], normalize='index') * 100
embarked_labels = {'S': 'Southampton', 'C': 'Cherbourg', 'Q': 'Queenstown'}
survival_by_embarked.index = [embarked_labels[x] for x in survival_by_embarked.index]
survival_by_embarked.plot(kind='bar', ax=ax3, color=['#d62728', '#2ca02c'], edgecolor='black', linewidth=1.5)
ax3.set_title('Survival Rate by Embarkation Port', fontsize=12, fontweight='bold')
ax3.set_ylabel('Percentage (%)', fontsize=11, fontweight='bold')
ax3.set_xlabel('Port', fontsize=11, fontweight='bold')
ax3.legend(['Did Not Survive', 'Survived'])
ax3.set_xticklabels(['Cherbourg', 'Queenstown', 'Southampton'], rotation=45)
ax3.grid(axis='y', alpha=0.3)

# 4. Survival by SibSp
ax4 = plt.subplot(2, 3, 4)
survival_by_sibsp = pd.crosstab(df['SibSp'], df['Survived'], normalize='index') * 100
survival_by_sibsp.plot(kind='bar', ax=ax4, color=['#d62728', '#2ca02c'], edgecolor='black', linewidth=1.5)
ax4.set_title('Survival Rate by Number of Siblings/Spouses', fontsize=12, fontweight='bold')
ax4.set_ylabel('Percentage (%)', fontsize=11, fontweight='bold')
ax4.set_xlabel('SibSp', fontsize=11, fontweight='bold')
ax4.legend(['Did Not Survive', 'Survived'])
ax4.grid(axis='y', alpha=0.3)
ax4.set_xticklabels(ax4.get_xticklabels(), rotation=45)

# 5. Survival by Parch
ax5 = plt.subplot(2, 3, 5)
survival_by_parch = pd.crosstab(df['Parch'], df['Survived'], normalize='index') * 100
survival_by_parch.plot(kind='bar', ax=ax5, color=['#d62728', '#2ca02c'], edgecolor='black', linewidth=1.5)
ax5.set_title('Survival Rate by Number of Parents/Children', fontsize=12, fontweight='bold')
ax5.set_ylabel('Percentage (%)', fontsize=11, fontweight='bold')
ax5.set_xlabel('Parch', fontsize=11, fontweight='bold')
ax5.legend(['Did Not Survive', 'Survived'])
ax5.grid(axis='y', alpha=0.3)
ax5.set_xticklabels(ax5.get_xticklabels(), rotation=45)

# 6. Fare by Survival (Box Plot)
ax6 = plt.subplot(2, 3, 6)
df.boxplot(column='Fare', by='Survived', ax=ax6)
ax6.set_xlabel('Survived (0=No, 1=Yes)', fontsize=11, fontweight='bold')
ax6.set_ylabel('Fare ($)', fontsize=11, fontweight='bold')
ax6.set_title('Fare Distribution by Survival Status', fontsize=12, fontweight='bold')
plt.sca(ax6)
plt.xticks([1, 2], ['Did Not Survive', 'Survived'])

plt.suptitle('Titanic Dataset - Bivariate Analysis (Survival vs Other Features)', fontsize=16, fontweight='bold', y=0.995)
plt.tight_layout()
plt.savefig('4_Bivariate_Analysis_Survival.png', dpi=300, bbox_inches='tight')
print("✓ Bivariate Analysis (Survival) saved: 4_Bivariate_Analysis_Survival.png")
plt.close()
