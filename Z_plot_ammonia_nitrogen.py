import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

# Load your trimmed CSV
csv_file = r"C:\Users\anton\Downloads\Vscode-20250824T151820Z-1-001\Bioinformatics\project_FRoNF\MAGs_lakes_Sweden_Finland_trimmed.csv"
df = pd.read_csv(csv_file)

# Filter to remove outliers
df_filtered = df[(df["ammonium"] < 50) & (df["nitrate"] < 1.5)]

# Nitrogen targets
targets = ["nitrite", "nitrate"]

for target in targets:
    # Apply further filtering for nitrite if needed
    if target == "nitrite":
        df_plot = df_filtered[df_filtered["nitrite"] < 1.5]  # optional threshold for nitrite
    else:
        df_plot = df_filtered

    x = df_plot["ammonium"]
    y = df_plot[target]

    # Linear regression
    slope, intercept, r_value, p_value, std_err = linregress(x, y)

    # Plot
    plt.figure(figsize=(6, 4))
    plt.scatter(x, y, color='green', alpha=0.6, label='Data points')
    plt.plot(x, intercept + slope * x, 'r', label=f'Linear fit (R²={r_value**2:.2f})')
    plt.xlabel("Ammonium")
    plt.ylabel(f"{target} concentration")
    plt.title(f"Ammonium vs {target} (filtered)")
    plt.legend()
    plt.tight_layout()
    plt.show()