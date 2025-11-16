
# Create Outlier Analysis visualization
fig = plt.figure(figsize=(16, 10))

# 1. Age - Outliers using IQR method
ax1 = plt.subplot(2, 3, 1)
age_data = df['Age'].dropna()
Q1_age = age_data.quantile(0.25)
Q3_age = age_data.quantile(0.75)
IQR_age = Q3_age - Q1_age
lower_bound_age = Q1_age - 1.5 * IQR_age
upper_bound_age = Q3_age + 1.5 * IQR_age
outliers_age = age_data[(age_data < lower_bound_age) | (age_data > upper_bound_age)]

ax1.scatter(range(len(age_data)), age_data, alpha=0.5, color='#1f77b4', s=20, label='Normal')
ax1.scatter(age_data[age_data.isin(outliers_age)].index, outliers_age, color='red', s=100, marker='D', label='Outliers', edgecolors='black')
ax1.axhline(y=upper_bound_age, color='red', linestyle='--', linewidth=2, label=f'Upper Bound: {upper_bound_age:.1f}')
ax1.set_ylabel('Age (years)', fontsize=11, fontweight='bold')
ax1.set_title(f'Age Outliers (Found: {len(outliers_age)})', fontsize=12, fontweight='bold')
ax1.legend()
ax1.grid(alpha=0.3)

# 2. Fare - Outliers using IQR method
ax2 = plt.subplot(2, 3, 2)
fare_data = df['Fare']
Q1_fare = fare_data.quantile(0.25)
Q3_fare = fare_data.quantile(0.75)
IQR_fare = Q3_fare - Q1_fare
lower_bound_fare = Q1_fare - 1.5 * IQR_fare
upper_bound_fare = Q3_fare + 1.5 * IQR_fare
outliers_fare = fare_data[(fare_data < lower_bound_fare) | (fare_data > upper_bound_fare)]

ax2.scatter(range(len(fare_data)), fare_data, alpha=0.5, color='#1f77b4', s=20, label='Normal')
ax2.scatter(fare_data[fare_data.isin(outliers_fare)].index, outliers_fare, color='red', s=100, marker='D', label='Outliers', edgecolors='black')
ax2.axhline(y=upper_bound_fare, color='red', linestyle='--', linewidth=2, label=f'Upper Bound: {upper_bound_fare:.1f}')
ax2.set_ylabel('Fare ($)', fontsize=11, fontweight='bold')
ax2.set_title(f'Fare Outliers (Found: {len(outliers_fare)})', fontsize=12, fontweight='bold')
ax2.legend()
ax2.grid(alpha=0.3)

# 3. SibSp - Distribution
ax3 = plt.subplot(2, 3, 3)
sibsp_data = df['SibSp']
Q1_sibsp = sibsp_data.quantile(0.25)
Q3_sibsp = sibsp_data.quantile(0.75)
IQR_sibsp = Q3_sibsp - Q1_sibsp
upper_bound_sibsp = Q3_sibsp + 1.5 * IQR_sibsp
outliers_sibsp = sibsp_data[sibsp_data > upper_bound_sibsp]

ax3.scatter(range(len(sibsp_data)), sibsp_data, alpha=0.5, color='#1f77b4', s=20, label='Normal')
ax3.scatter(sibsp_data[sibsp_data.isin(outliers_sibsp)].index, outliers_sibsp, color='red', s=100, marker='D', label='Outliers', edgecolors='black')
ax3.axhline(y=upper_bound_sibsp, color='red', linestyle='--', linewidth=2, label=f'Upper Bound: {upper_bound_sibsp:.1f}')
ax3.set_ylabel('Count', fontsize=11, fontweight='bold')
ax3.set_title(f'SibSp Outliers (Found: {len(outliers_sibsp)})', fontsize=12, fontweight='bold')
ax3.legend()
ax3.grid(alpha=0.3)

# 4. Age - Box Plot with Outlier Highlighting
ax4 = plt.subplot(2, 3, 4)
bp_age = ax4.boxplot(age_data, vert=True, patch_artist=True, widths=0.5)
bp_age['boxes'][0].set_facecolor('#1f77b4')
bp_age['boxes'][0].set_alpha(0.6)
outlier_vals_age = outliers_age.values
ax4.scatter([1]*len(outlier_vals_age), outlier_vals_age, color='red', s=100, marker='D', zorder=3, edgecolors='black')
ax4.set_ylabel('Age (years)', fontsize=11, fontweight='bold')
ax4.set_title('Age Distribution with Outliers', fontsize=12, fontweight='bold')
ax4.set_xticklabels(['Age'])
ax4.grid(axis='y', alpha=0.3)

# 5. Fare - Box Plot with Outlier Highlighting
ax5 = plt.subplot(2, 3, 5)
bp_fare = ax5.boxplot(fare_data, vert=True, patch_artist=True, widths=0.5)
bp_fare['boxes'][0].set_facecolor('#ff7f0e')
bp_fare['boxes'][0].set_alpha(0.6)
outlier_vals_fare = outliers_fare.values
ax5.scatter([1]*len(outlier_vals_fare), outlier_vals_fare, color='red', s=50, marker='D', zorder=3, alpha=0.6, edgecolors='black')
ax5.set_ylabel('Fare ($)', fontsize=11, fontweight='bold')
ax5.set_title('Fare Distribution with Outliers', fontsize=12, fontweight='bold')
ax5.set_xticklabels(['Fare'])
ax5.grid(axis='y', alpha=0.3)

# 6. Outlier Summary Statistics
ax6 = plt.subplot(2, 3, 6)
ax6.axis('off')
outlier_text = "Outlier Analysis Summary (IQR Method):\n\n"
outlier_text += f"AGE:\n"
outlier_text += f"  • Q1: {Q1_age:.1f}, Q3: {Q3_age:.1f}\n"
outlier_text += f"  • IQR: {IQR_age:.1f}\n"
outlier_text += f"  • Bounds: [{lower_bound_age:.1f}, {upper_bound_age:.1f}]\n"
outlier_text += f"  • Outliers Found: {len(outliers_age)}\n"
outlier_text += f"  • Outlier %: {len(outliers_age)/len(age_data)*100:.2f}%\n\n"

outlier_text += f"FARE:\n"
outlier_text += f"  • Q1: ${Q1_fare:.2f}, Q3: ${Q3_fare:.2f}\n"
outlier_text += f"  • IQR: ${IQR_fare:.2f}\n"
outlier_text += f"  • Bounds: [${lower_bound_fare:.2f}, ${upper_bound_fare:.2f}]\n"
outlier_text += f"  • Outliers Found: {len(outliers_fare)}\n"
outlier_text += f"  • Outlier %: {len(outliers_fare)/len(fare_data)*100:.2f}%\n\n"

outlier_text += f"SIBSP:\n"
outlier_text += f"  • Q1: {Q1_sibsp}, Q3: {Q3_sibsp}\n"
outlier_text += f"  • IQR: {IQR_sibsp}\n"
outlier_text += f"  • Bounds: [Inf, {upper_bound_sibsp:.1f}]\n"
outlier_text += f"  • Outliers Found: {len(outliers_sibsp)}\n"
outlier_text += f"  • Outlier %: {len(outliers_sibsp)/len(sibsp_data)*100:.2f}%\n"

ax6.text(0.05, 0.95, outlier_text, transform=ax6.transAxes, fontsize=9.5, 
         verticalalignment='top', fontfamily='monospace', 
         bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.7, pad=1))

plt.suptitle('Titanic Dataset - Outlier Detection Analysis', fontsize=16, fontweight='bold', y=0.995)
plt.tight_layout()
plt.savefig('10_Outlier_Analysis.png', dpi=300, bbox_inches='tight')
print("✓ Outlier Analysis saved: 10_Outlier_Analysis.png")
plt.close()

print(f"\nOutlier Summary:")
print(f"  Age outliers: {len(outliers_age)} ({len(outliers_age)/len(age_data)*100:.2f}%)")
print(f"  Fare outliers: {len(outliers_fare)} ({len(outliers_fare)/len(fare_data)*100:.2f}%)")
print(f"  SibSp outliers: {len(outliers_sibsp)} ({len(outliers_sibsp)/len(sibsp_data)*100:.2f}%)")
