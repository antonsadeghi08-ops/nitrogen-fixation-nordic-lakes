import pandas as pd

# Input CSV path (full CSV with all metadata)
input_csv = r"C:\Users\anton\Downloads\Vscode-20250824T151820Z-1-001\Bioinformatics\project_FRoNF\MAGs_lakes_Sweden_Finland_nitrogen_with_path.csv"

# Output CSV path (trimmed CSV with accession added)
output_csv = r"C:\Users\anton\Downloads\Vscode-20250824T151820Z-1-001\Bioinformatics\project_FRoNF\MAGs_lakes_Sweden_Finland_trimmed_with_accession.csv"

# Columns to keep and their new names
columns_to_keep = {
    "bin_id": "bin_id",
    "completeness": "completeness",
    "contamination": "contamination",
    "length": "length",
    "nb_contigs": "nb_contigs",
    "path": "path",
    "site name": "site_name",
    "geographic location (latitude)": "latitude",
    "ammonium": "ammonium",
    "nitrite": "nitrite",
    "nitrate": "nitrate",
    "sample_accession": "sample_accession"  # <-- added accession
}

# Read only the required columns
df = pd.read_csv(input_csv, usecols=columns_to_keep.keys(), low_memory=False)

# Rename columns
df = df.rename(columns=columns_to_keep)

# Save trimmed CSV
df.to_csv(output_csv, index=False)

print(f"Trimmed CSV with accession saved to: {output_csv}")