
# Create Correlation Matrix
numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
corr_matrix = df[numeric_cols].corr()

print("Correlation Matrix:")
print(corr_matrix.round(3))

# Visualize Correlation Matrix - Heatmap
fig, ax = plt.subplots(figsize=(10, 8))
sns.heatmap(corr_matrix, annot=True, fmt='.3f', cmap='coolwarm', center=0, 
            cbar_kws={'label': 'Correlation Coefficient'}, linewidths=1, 
            linecolor='gray', ax=ax, vmin=-1, vmax=1)
ax.set_title('Correlation Matrix - Titanic Dataset', fontsize=14, fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig('3_Correlation_Heatmap.png', dpi=300, bbox_inches='tight')
print("\n✓ Correlation Heatmap saved: 3_Correlation_Heatmap.png")
plt.close()

# Save correlation matrix to CSV
corr_matrix.to_csv('correlation_matrix.csv')
print("✓ Correlation matrix saved: correlation_matrix.csv")
