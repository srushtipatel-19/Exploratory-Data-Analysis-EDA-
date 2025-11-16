
# Create Scatter Plots for numeric features
fig = plt.figure(figsize=(16, 10))

# 1. Age vs Fare (colored by Survival)
ax1 = plt.subplot(2, 3, 1)
for survived in [0, 1]:
    mask = df['Survived'] == survived
    label = 'Survived' if survived == 1 else 'Did Not Survive'
    color = '#2ca02c' if survived == 1 else '#d62728'
    ax1.scatter(df[mask]['Age'], df[mask]['Fare'], label=label, alpha=0.6, color=color, edgecolors='black', linewidth=0.5)
ax1.set_xlabel('Age (years)', fontsize=11, fontweight='bold')
ax1.set_ylabel('Fare ($)', fontsize=11, fontweight='bold')
ax1.set_title('Age vs Fare (by Survival)', fontsize=12, fontweight='bold')
ax1.legend()
ax1.grid(alpha=0.3)

# 2. Age vs Pclass (colored by Survival)
ax2 = plt.subplot(2, 3, 2)
for survived in [0, 1]:
    mask = df['Survived'] == survived
    label = 'Survived' if survived == 1 else 'Did Not Survive'
    color = '#2ca02c' if survived == 1 else '#d62728'
    ax2.scatter(df[mask]['Age'], df[mask]['Pclass'], label=label, alpha=0.6, color=color, edgecolors='black', linewidth=0.5)
ax2.set_xlabel('Age (years)', fontsize=11, fontweight='bold')
ax2.set_ylabel('Passenger Class', fontsize=11, fontweight='bold')
ax2.set_title('Age vs Passenger Class (by Survival)', fontsize=12, fontweight='bold')
ax2.set_yticks([1, 2, 3])
ax2.legend()
ax2.grid(alpha=0.3)

# 3. SibSp vs Parch (colored by Survival)
ax3 = plt.subplot(2, 3, 3)
for survived in [0, 1]:
    mask = df['Survived'] == survived
    label = 'Survived' if survived == 1 else 'Did Not Survive'
    color = '#2ca02c' if survived == 1 else '#d62728'
    ax3.scatter(df[mask]['SibSp'], df[mask]['Parch'], label=label, alpha=0.6, color=color, edgecolors='black', linewidth=0.5)
ax3.set_xlabel('Number of Siblings/Spouses', fontsize=11, fontweight='bold')
ax3.set_ylabel('Number of Parents/Children', fontsize=11, fontweight='bold')
ax3.set_title('SibSp vs Parch (by Survival)', fontsize=12, fontweight='bold')
ax3.legend()
ax3.grid(alpha=0.3)

# 4. Family Size vs Survival
ax4 = plt.subplot(2, 3, 4)
df['FamilySize'] = df['SibSp'] + df['Parch'] + 1
family_survival = df.groupby('FamilySize')['Survived'].agg(['sum', 'count'])
family_survival['survival_rate'] = (family_survival['sum'] / family_survival['count'] * 100)
ax4.bar(family_survival.index, family_survival['survival_rate'], color='#1f77b4', edgecolor='black', linewidth=1.5)
ax4.set_xlabel('Family Size', fontsize=11, fontweight='bold')
ax4.set_ylabel('Survival Rate (%)', fontsize=11, fontweight='bold')
ax4.set_title('Survival Rate by Family Size', fontsize=12, fontweight='bold')
ax4.grid(axis='y', alpha=0.3)

# 5. Fare vs Survival (Violin Plot)
ax5 = plt.subplot(2, 3, 5)
parts = ax5.violinplot([df[df['Survived']==0]['Fare'].dropna(), df[df['Survived']==1]['Fare'].dropna()], 
                        positions=[0, 1], showmeans=True, showextrema=True)
ax5.set_xticks([0, 1])
ax5.set_xticklabels(['Did Not Survive', 'Survived'])
ax5.set_ylabel('Fare ($)', fontsize=11, fontweight='bold')
ax5.set_title('Fare Distribution by Survival Status (Violin Plot)', fontsize=12, fontweight='bold')
ax5.grid(axis='y', alpha=0.3)

# 6. Age vs Survival (Violin Plot)
ax6 = plt.subplot(2, 3, 6)
parts = ax6.violinplot([df[df['Survived']==0]['Age'].dropna(), df[df['Survived']==1]['Age'].dropna()], 
                        positions=[0, 1], showmeans=True, showextrema=True)
ax6.set_xticks([0, 1])
ax6.set_xticklabels(['Did Not Survive', 'Survived'])
ax6.set_ylabel('Age (years)', fontsize=11, fontweight='bold')
ax6.set_title('Age Distribution by Survival Status (Violin Plot)', fontsize=12, fontweight='bold')
ax6.grid(axis='y', alpha=0.3)

plt.suptitle('Titanic Dataset - Scatter & Violin Plots Analysis', fontsize=16, fontweight='bold', y=0.995)
plt.tight_layout()
plt.savefig('5_Scatter_Violin_Plots.png', dpi=300, bbox_inches='tight')
print("✓ Scatter & Violin Plots saved: 5_Scatter_Violin_Plots.png")
plt.close()
