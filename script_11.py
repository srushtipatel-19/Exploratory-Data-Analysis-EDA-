
# Create Distribution Comparison Plots (fixed)
fig = plt.figure(figsize=(16, 10))

# 1. Age Distribution - Survived vs Not Survived
ax1 = plt.subplot(2, 3, 1)
ax1.hist(df[df['Survived']==0]['Age'].dropna(), bins=25, alpha=0.6, label='Did Not Survive', color='#d62728', edgecolor='black')
ax1.hist(df[df['Survived']==1]['Age'].dropna(), bins=25, alpha=0.6, label='Survived', color='#2ca02c', edgecolor='black')
ax1.set_xlabel('Age (years)', fontsize=11, fontweight='bold')
ax1.set_ylabel('Frequency', fontsize=11, fontweight='bold')
ax1.set_title('Age Distribution by Survival Status', fontsize=12, fontweight='bold')
ax1.legend()
ax1.grid(axis='y', alpha=0.3)

# 2. Fare Distribution - Survived vs Not Survived
ax2 = plt.subplot(2, 3, 2)
ax2.hist(df[df['Survived']==0]['Fare'], bins=30, alpha=0.6, label='Did Not Survive', color='#d62728', edgecolor='black')
ax2.hist(df[df['Survived']==1]['Fare'], bins=30, alpha=0.6, label='Survived', color='#2ca02c', edgecolor='black')
ax2.set_xlabel('Fare ($)', fontsize=11, fontweight='bold')
ax2.set_ylabel('Frequency', fontsize=11, fontweight='bold')
ax2.set_title('Fare Distribution by Survival Status', fontsize=12, fontweight='bold')
ax2.legend()
ax2.grid(axis='y', alpha=0.3)

# 3. SibSp Distribution - Survived vs Not Survived
ax3 = plt.subplot(2, 3, 3)
sibsp_all = sorted(df['SibSp'].unique())
sibsp_survived = [df[(df['Survived']==1) & (df['SibSp']==s)].shape[0] for s in sibsp_all]
sibsp_not_survived = [df[(df['Survived']==0) & (df['SibSp']==s)].shape[0] for s in sibsp_all]
x = np.arange(len(sibsp_all))
width = 0.35
ax3.bar(x - width/2, sibsp_not_survived, width, label='Did Not Survive', color='#d62728', edgecolor='black')
ax3.bar(x + width/2, sibsp_survived, width, label='Survived', color='#2ca02c', edgecolor='black')
ax3.set_xlabel('Number of Siblings/Spouses', fontsize=11, fontweight='bold')
ax3.set_ylabel('Count', fontsize=11, fontweight='bold')
ax3.set_title('SibSp Distribution by Survival Status', fontsize=12, fontweight='bold')
ax3.set_xticks(x)
ax3.set_xticklabels(sibsp_all)
ax3.legend()
ax3.grid(axis='y', alpha=0.3)

# 4. Parch Distribution - Survived vs Not Survived
ax4 = plt.subplot(2, 3, 4)
parch_all = sorted(df['Parch'].unique())
parch_survived = [df[(df['Survived']==1) & (df['Parch']==p)].shape[0] for p in parch_all]
parch_not_survived = [df[(df['Survived']==0) & (df['Parch']==p)].shape[0] for p in parch_all]
x = np.arange(len(parch_all))
width = 0.35
ax4.bar(x - width/2, parch_not_survived, width, label='Did Not Survive', color='#d62728', edgecolor='black')
ax4.bar(x + width/2, parch_survived, width, label='Survived', color='#2ca02c', edgecolor='black')
ax4.set_xlabel('Number of Parents/Children', fontsize=11, fontweight='bold')
ax4.set_ylabel('Count', fontsize=11, fontweight='bold')
ax4.set_title('Parch Distribution by Survival Status', fontsize=12, fontweight='bold')
ax4.set_xticks(x)
ax4.set_xticklabels(parch_all)
ax4.legend()
ax4.grid(axis='y', alpha=0.3)

# 5. Pclass Distribution - Survived vs Not Survived
ax5 = plt.subplot(2, 3, 5)
pclass_survived = [df[(df['Survived']==1) & (df['Pclass']==p)].shape[0] for p in [1, 2, 3]]
pclass_not_survived = [df[(df['Survived']==0) & (df['Pclass']==p)].shape[0] for p in [1, 2, 3]]
x = np.arange(3)
width = 0.35
ax5.bar(x - width/2, pclass_not_survived, width, label='Did Not Survive', color='#d62728', edgecolor='black')
ax5.bar(x + width/2, pclass_survived, width, label='Survived', color='#2ca02c', edgecolor='black')
ax5.set_xlabel('Passenger Class', fontsize=11, fontweight='bold')
ax5.set_ylabel('Count', fontsize=11, fontweight='bold')
ax5.set_title('Passenger Class Distribution by Survival', fontsize=12, fontweight='bold')
ax5.set_xticks([0, 1, 2])
ax5.set_xticklabels(['1st', '2nd', '3rd'])
ax5.legend()
ax5.grid(axis='y', alpha=0.3)

# 6. Family Size Distribution - Survived vs Not Survived
ax6 = plt.subplot(2, 3, 6)
family_all = sorted(df['FamilySize'].unique())
family_survived = [df[(df['Survived']==1) & (df['FamilySize']==f)].shape[0] for f in family_all]
family_not_survived = [df[(df['Survived']==0) & (df['FamilySize']==f)].shape[0] for f in family_all]
x = np.arange(len(family_all))
width = 0.35
ax6.bar(x - width/2, family_not_survived, width, label='Did Not Survive', color='#d62728', edgecolor='black')
ax6.bar(x + width/2, family_survived, width, label='Survived', color='#2ca02c', edgecolor='black')
ax6.set_xlabel('Family Size', fontsize=11, fontweight='bold')
ax6.set_ylabel('Count', fontsize=11, fontweight='bold')
ax6.set_title('Family Size Distribution by Survival Status', fontsize=12, fontweight='bold')
ax6.set_xticks(x)
ax6.set_xticklabels(family_all)
ax6.legend()
ax6.grid(axis='y', alpha=0.3)

plt.suptitle('Titanic Dataset - Distribution Comparisons by Survival Status', fontsize=16, fontweight='bold', y=0.995)
plt.tight_layout()
plt.savefig('8_Distribution_Comparisons.png', dpi=300, bbox_inches='tight')
print("✓ Distribution Comparisons saved: 8_Distribution_Comparisons.png")
plt.close()
