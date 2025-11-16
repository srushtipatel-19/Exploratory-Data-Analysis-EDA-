
# Create advanced bivariate plots (fixed)
fig = plt.figure(figsize=(16, 10))

# 1. Sex & Pclass vs Survival (Heatmap)
ax1 = plt.subplot(2, 3, 1)
sex_class_survival = pd.crosstab([df['Sex'], df['Pclass']], df['Survived'])
sex_class_survival_rate = sex_class_survival[1] / (sex_class_survival[0] + sex_class_survival[1]) * 100
sex_class_df = sex_class_survival_rate.unstack()
sns.heatmap(sex_class_df, annot=True, fmt='.1f', cmap='RdYlGn', ax=ax1, cbar_kws={'label': 'Survival Rate (%)'}, 
            vmin=0, vmax=100, linewidths=1, linecolor='gray')
ax1.set_title('Survival Rate: Gender × Passenger Class', fontsize=12, fontweight='bold')
ax1.set_xlabel('Passenger Class', fontsize=11, fontweight='bold')
ax1.set_ylabel('Gender', fontsize=11, fontweight='bold')

# 2. Age Groups vs Survival
ax2 = plt.subplot(2, 3, 2)
df['AgeGroup'] = pd.cut(df['Age'], bins=[0, 5, 12, 18, 35, 50, 80], 
                         labels=['0-5', '5-12', '12-18', '18-35', '35-50', '50+'])
age_group_survival = pd.crosstab(df['AgeGroup'], df['Survived'], normalize='index') * 100
age_group_survival.plot(kind='bar', ax=ax2, color=['#d62728', '#2ca02c'], edgecolor='black', linewidth=1.5)
ax2.set_title('Survival Rate by Age Group', fontsize=12, fontweight='bold')
ax2.set_ylabel('Percentage (%)', fontsize=11, fontweight='bold')
ax2.set_xlabel('Age Group', fontsize=11, fontweight='bold')
ax2.legend(['Did Not Survive', 'Survived'])
ax2.set_xticklabels(ax2.get_xticklabels(), rotation=45)
ax2.grid(axis='y', alpha=0.3)

# 3. Fare Groups vs Survival
ax3 = plt.subplot(2, 3, 3)
df['FareGroup'] = pd.cut(df['Fare'], bins=4, labels=['Low', 'Medium-Low', 'Medium-High', 'High'])
fare_group_counts = pd.crosstab(df['FareGroup'], df['Survived'])
fare_group_rate = fare_group_counts[1] / (fare_group_counts[0] + fare_group_counts[1]) * 100
ax3.bar(range(len(fare_group_rate)), fare_group_rate.values, color='#1f77b4', edgecolor='black', linewidth=1.5)
ax3.set_xticks(range(len(fare_group_rate)))
ax3.set_xticklabels(['Low', 'Medium-Low', 'Medium-High', 'High'], rotation=45)
ax3.set_ylabel('Survival Rate (%)', fontsize=11, fontweight='bold')
ax3.set_title('Survival Rate by Fare Group', fontsize=12, fontweight='bold')
ax3.grid(axis='y', alpha=0.3)

# 4. Pclass × Gender (Count Heatmap)
ax4 = plt.subplot(2, 3, 4)
pclass_gender = pd.crosstab(df['Pclass'], df['Sex'], margins=False)
sns.heatmap(pclass_gender, annot=True, fmt='d', cmap='Blues', ax=ax4, cbar_kws={'label': 'Count'}, 
            linewidths=1, linecolor='gray')
ax4.set_title('Passenger Count: Class × Gender', fontsize=12, fontweight='bold')
ax4.set_ylabel('Passenger Class', fontsize=11, fontweight='bold')
ax4.set_xlabel('Gender', fontsize=11, fontweight='bold')

# 5. SibSp × Parch Interaction
ax5 = plt.subplot(2, 3, 5)
df['FamilyGroup'] = df['SibSp'] + df['Parch']
family_group_survival = pd.crosstab(df['FamilyGroup'], df['Survived'], normalize='index') * 100
family_group_survival.plot(kind='bar', ax=ax5, color=['#d62728', '#2ca02c'], edgecolor='black', linewidth=1.5)
ax5.set_title('Survival Rate by Total Family Members', fontsize=12, fontweight='bold')
ax5.set_ylabel('Percentage (%)', fontsize=11, fontweight='bold')
ax5.set_xlabel('Number of Family Members (excluding self)', fontsize=11, fontweight='bold')
ax5.legend(['Did Not Survive', 'Survived'])
ax5.set_xticklabels(ax5.get_xticklabels(), rotation=45)
ax5.grid(axis='y', alpha=0.3)

# 6. Embarked × Sex vs Survival
ax6 = plt.subplot(2, 3, 6)
embarked_sex_survival = pd.crosstab([df['Embarked'], df['Sex']], df['Survived'], normalize='index') * 100
embarked_sex_survival_rate = embarked_sex_survival[1]
embarked_sex_df = embarked_sex_survival_rate.unstack()
embarked_labels = {'S': 'Southampton', 'C': 'Cherbourg', 'Q': 'Queenstown'}
embarked_sex_df.index = [embarked_labels.get(x, x) for x in embarked_sex_df.index]
sns.heatmap(embarked_sex_df, annot=True, fmt='.1f', cmap='RdYlGn', ax=ax6, cbar_kws={'label': 'Survival Rate (%)'}, 
            vmin=0, vmax=100, linewidths=1, linecolor='gray')
ax6.set_title('Survival Rate: Port × Gender', fontsize=12, fontweight='bold')
ax6.set_xlabel('Gender', fontsize=11, fontweight='bold')
ax6.set_ylabel('Embarkation Port', fontsize=11, fontweight='bold')

plt.suptitle('Titanic Dataset - Advanced Bivariate Analysis', fontsize=16, fontweight='bold', y=0.995)
plt.tight_layout()
plt.savefig('6_Advanced_Bivariate_Analysis.png', dpi=300, bbox_inches='tight')
print("✓ Advanced Bivariate Analysis saved: 6_Advanced_Bivariate_Analysis.png")
plt.close()
