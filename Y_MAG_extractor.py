import pandas as pd

# Path to your trimmed CSV with accession
input_csv = r"C:\Users\anton\Downloads\Vscode-20250824T151820Z-1-001\Bioinformatics\project_FRoNF\MAGs_lakes_Sweden_Finland_trimmed_with_accession.csv"

# Output text file for ENA accessions
output_txt = r"C:\Users\anton\Downloads\Vscode-20250824T151820Z-1-001\Bioinformatics\project_FRoNF\ena_accessions.txt"

# Read CSV
df = pd.read_csv(input_csv)

# Extract the 'sample_accession' column and drop duplicates
accessions = df['sample_accession'].dropna().unique()

# Save to a text file (one accession per line)
with open(output_txt, 'w') as f:
    for acc in accessions:
        f.write(f"{acc}\n")

print(f"Saved {len(accessions)} unique ENA accessions to {output_txt}")
print("First 10 accessions:")
print(accessions[:10])