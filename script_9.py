
# Create Pairplot - Relationships between numeric features
# Create a subset for pairplot for better visualization
pairplot_cols = ['Age', 'Fare', 'Pclass', 'Survived']
df_pairplot = df[pairplot_cols].copy()

# Create pairplot
pairplot_fig = sns.pairplot(df_pairplot, hue='Survived', palette={0: '#d62728', 1: '#2ca02c'}, 
                            diag_kind='kde', plot_kws={'alpha': 0.6, 'edgecolor': 'k', 's': 30})
pairplot_fig.fig.suptitle('Titanic Dataset - Pairplot (Numeric Features)', fontsize=16, fontweight='bold', y=1.00)
plt.tight_layout()
plt.savefig('7_Pairplot_Numeric_Features.png', dpi=300, bbox_inches='tight')
print("✓ Pairplot saved: 7_Pairplot_Numeric_Features.png")
plt.close()
