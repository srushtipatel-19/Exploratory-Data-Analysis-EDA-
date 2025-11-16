
# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (15, 12)

# Create a comprehensive figure with multiple subplots
fig = plt.figure(figsize=(18, 14))

# 1. Survival Distribution (Bar Plot)
ax1 = plt.subplot(3, 3, 1)
survival_counts = df['Survived'].value_counts()
colors_survival = ['#d62728', '#2ca02c']
ax1.bar(['Did Not Survive', 'Survived'], survival_counts.values, color=colors_survival, edgecolor='black', linewidth=1.5)
ax1.set_ylabel('Count', fontsize=11, fontweight='bold')
ax1.set_title('Survival Distribution', fontsize=12, fontweight='bold')
ax1.grid(axis='y', alpha=0.3)
for i, v in enumerate(survival_counts.values):
    ax1.text(i, v + 10, str(v), ha='center', fontweight='bold')

# 2. Age Distribution (Histogram)
ax2 = plt.subplot(3, 3, 2)
ax2.hist(df['Age'].dropna(), bins=30, color='#1f77b4', edgecolor='black', alpha=0.7)
ax2.set_xlabel('Age', fontsize=11, fontweight='bold')
ax2.set_ylabel('Frequency', fontsize=11, fontweight='bold')
ax2.set_title('Age Distribution', fontsize=12, fontweight='bold')
ax2.axvline(df['Age'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {df["Age"].mean():.1f}')
ax2.axvline(df['Age'].median(), color='green', linestyle='--', linewidth=2, label=f'Median: {df["Age"].median():.1f}')
ax2.legend()
ax2.grid(axis='y', alpha=0.3)

# 3. Passenger Class Distribution (Bar Plot)
ax3 = plt.subplot(3, 3, 3)
pclass_counts = df['Pclass'].value_counts().sort_index()
ax3.bar(['1st Class', '2nd Class', '3rd Class'], pclass_counts.values, color=['#FFD700', '#C0C0C0', '#CD7F32'], edgecolor='black', linewidth=1.5)
ax3.set_ylabel('Count', fontsize=11, fontweight='bold')
ax3.set_title('Passenger Class Distribution', fontsize=12, fontweight='bold')
ax3.grid(axis='y', alpha=0.3)
for i, v in enumerate(pclass_counts.values):
    ax3.text(i, v + 10, str(v), ha='center', fontweight='bold')

# 4. Fare Distribution (Histogram)
ax4 = plt.subplot(3, 3, 4)
ax4.hist(df['Fare'], bins=40, color='#ff7f0e', edgecolor='black', alpha=0.7)
ax4.set_xlabel('Fare ($)', fontsize=11, fontweight='bold')
ax4.set_ylabel('Frequency', fontsize=11, fontweight='bold')
ax4.set_title('Fare Distribution', fontsize=12, fontweight='bold')
ax4.grid(axis='y', alpha=0.3)

# 5. Sex Distribution (Pie Chart)
ax5 = plt.subplot(3, 3, 5)
sex_counts = df['Sex'].value_counts()
colors_sex = ['#1f77b4', '#ff7f0e']
wedges, texts, autotexts = ax5.pie(sex_counts.values, labels=['Male', 'Female'], autopct='%1.1f%%', 
                                     colors=colors_sex, startangle=90, textprops={'fontsize': 10, 'fontweight': 'bold'})
ax5.set_title('Gender Distribution', fontsize=12, fontweight='bold')

# 6. Age by Survival (Box Plot)
ax6 = plt.subplot(3, 3, 6)
df.boxplot(column='Age', by='Survived', ax=ax6)
ax6.set_xlabel('Survived (0=No, 1=Yes)', fontsize=11, fontweight='bold')
ax6.set_ylabel('Age', fontsize=11, fontweight='bold')
ax6.set_title('Age Distribution by Survival Status', fontsize=12, fontweight='bold')
plt.sca(ax6)
plt.xticks([1, 2], ['Did Not Survive', 'Survived'])

# 7. SibSp Distribution (Bar Plot)
ax7 = plt.subplot(3, 3, 7)
sibsp_counts = df['SibSp'].value_counts().sort_index()
ax7.bar(sibsp_counts.index, sibsp_counts.values, color='#2ca02c', edgecolor='black', alpha=0.7)
ax7.set_xlabel('Number of Siblings/Spouses', fontsize=11, fontweight='bold')
ax7.set_ylabel('Count', fontsize=11, fontweight='bold')
ax7.set_title('SibSp Distribution', fontsize=12, fontweight='bold')
ax7.grid(axis='y', alpha=0.3)

# 8. Parch Distribution (Bar Plot)
ax8 = plt.subplot(3, 3, 8)
parch_counts = df['Parch'].value_counts().sort_index()
ax8.bar(parch_counts.index, parch_counts.values, color='#d62728', edgecolor='black', alpha=0.7)
ax8.set_xlabel('Number of Parents/Children', fontsize=11, fontweight='bold')
ax8.set_ylabel('Count', fontsize=11, fontweight='bold')
ax8.set_title('Parch Distribution', fontsize=12, fontweight='bold')
ax8.grid(axis='y', alpha=0.3)

# 9. Embarked Distribution (Bar Plot)
ax9 = plt.subplot(3, 3, 9)
embarked_counts = df['Embarked'].value_counts()
embarked_labels = {'S': 'Southampton', 'C': 'Cherbourg', 'Q': 'Queenstown'}
ax9.bar([embarked_labels[x] for x in embarked_counts.index], embarked_counts.values, color=['#9467bd', '#8c564b', '#e377c2'], edgecolor='black', linewidth=1.5)
ax9.set_ylabel('Count', fontsize=11, fontweight='bold')
ax9.set_title('Embarkation Port Distribution', fontsize=12, fontweight='bold')
ax9.grid(axis='y', alpha=0.3)
for i, v in enumerate(embarked_counts.values):
    ax9.text(i, v + 10, str(v), ha='center', fontweight='bold')

plt.suptitle('Titanic Dataset - Univariate Analysis', fontsize=16, fontweight='bold', y=0.995)
plt.tight_layout()
plt.savefig('1_Univariate_Analysis.png', dpi=300, bbox_inches='tight')
print("✓ Univariate Analysis saved: 1_Univariate_Analysis.png")
plt.close()
