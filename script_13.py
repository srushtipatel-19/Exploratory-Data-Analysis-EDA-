
# Create additional visualization - Missing Data Analysis
fig = plt.figure(figsize=(16, 10))

# 1. Missing Data Heatmap
ax1 = plt.subplot(2, 2, 1)
missing_data = df.isnull()
missing_counts = missing_data.sum()
missing_percentage = (missing_data.sum() / len(df) * 100).round(2)
missing_df = pd.DataFrame({
    'Column': missing_counts.index,
    'Missing Count': missing_counts.values,
    'Percentage': missing_percentage.values
}).sort_values('Missing Count', ascending=True)

colors_bar = ['#2ca02c' if x == 0 else '#ff7f0e' if x < 50 else '#d62728' for x in missing_df['Missing Count']]
ax1.barh(missing_df['Column'], missing_df['Missing Count'], color=colors_bar, edgecolor='black', linewidth=1.5)
ax1.set_xlabel('Number of Missing Values', fontsize=11, fontweight='bold')
ax1.set_title('Missing Values Count by Feature', fontsize=12, fontweight='bold')
ax1.grid(axis='x', alpha=0.3)
for i, (col, count, pct) in enumerate(zip(missing_df['Column'], missing_df['Missing Count'], missing_df['Percentage'])):
    ax1.text(count + 5, i, f'{count} ({pct}%)', va='center', fontweight='bold', fontsize=9)

# 2. Missing Data Percentage
ax2 = plt.subplot(2, 2, 2)
colors_pie = ['#2ca02c', '#ff7f0e', '#d62728']
missing_categories = ['No Missing Data', 'Low Missing (< 50%)', 'High Missing (> 50%)']
missing_counts_cat = [
    len(missing_df[missing_df['Missing Count'] == 0]),
    len(missing_df[(missing_df['Missing Count'] > 0) & (missing_df['Missing Count'] < 50)]),
    len(missing_df[missing_df['Missing Count'] >= 50])
]
wedges, texts, autotexts = ax2.pie(missing_counts_cat, labels=missing_categories, autopct='%1.0f%%', 
                                     colors=colors_pie, startangle=90, textprops={'fontsize': 10, 'fontweight': 'bold'})
ax2.set_title('Distribution of Missing Data Categories', fontsize=12, fontweight='bold')

# 3. Data Completeness Visualization
ax3 = plt.subplot(2, 2, 3)
completeness = (100 - missing_percentage).sort_values(ascending=True)
colors_complete = ['#d62728' if x < 50 else '#ff7f0e' if x < 90 else '#2ca02c' for x in completeness.values]
ax3.barh(completeness.index, completeness.values, color=colors_complete, edgecolor='black', linewidth=1.5)
ax3.set_xlabel('Data Completeness (%)', fontsize=11, fontweight='bold')
ax3.set_title('Data Completeness by Feature', fontsize=12, fontweight='bold')
ax3.set_xlim([0, 105])
ax3.grid(axis='x', alpha=0.3)
for i, (col, val) in enumerate(zip(completeness.index, completeness.values)):
    ax3.text(val - 3, i, f'{val:.1f}%', va='center', ha='right', fontweight='bold', fontsize=9, color='white')

# 4. Data Types Summary
ax4 = plt.subplot(2, 2, 4)
ax4.axis('off')
dtype_summary = df.dtypes.value_counts()
data_type_text = "Data Type Distribution:\n\n"
for dtype, count in dtype_summary.items():
    data_type_text += f"• {str(dtype)}: {count} columns\n"

data_type_text += "\n\nData Quality Summary:\n\n"
data_type_text += f"• Total Records: {len(df):,}\n"
data_type_text += f"• Total Columns: {len(df.columns)}\n"
data_type_text += f"• Duplicate Rows: {df.duplicated().sum()}\n"
data_type_text += f"• Features with 0% Missing: {len(missing_percentage[missing_percentage == 0])}\n"
data_type_text += f"• Features with < 20% Missing: {len(missing_percentage[missing_percentage < 20])}\n"
data_type_text += f"• Features with > 50% Missing: {len(missing_percentage[missing_percentage > 50])}\n"
data_type_text += f"• Overall Data Completeness: {(100 - missing_percentage.sum()/len(df.columns)):.1f}%\n"

ax4.text(0.05, 0.95, data_type_text, transform=ax4.transAxes, fontsize=11, 
         verticalalignment='top', fontfamily='monospace', 
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5, pad=1))

plt.suptitle('Titanic Dataset - Data Quality & Missing Values Analysis', fontsize=16, fontweight='bold', y=0.995)
plt.tight_layout()
plt.savefig('9_Missing_Data_Analysis.png', dpi=300, bbox_inches='tight')
print("✓ Missing Data Analysis saved: 9_Missing_Data_Analysis.png")
plt.close()
