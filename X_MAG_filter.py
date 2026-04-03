import os
import pandas as pd

# Set working directory to the script's location
os.chdir(os.path.dirname(__file__))

# Load tables
mag_table = pd.read_csv("master_table.csv")
sample_table = pd.read_csv("sample_contextual_v1.1.csv")

# Keep necessary MAG columns, including path to the FASTA/.tar.gz
mag_clean = mag_table[[
    'bin_id', 'completeness', 'contamination', 'length', 'nb_contigs', 'path'
]].copy()

# Extract sample_id from bin_id (everything before first underscore)
mag_clean['sample_id'] = mag_clean['bin_id'].str.extract(r"^(.*?)(?=_)")

# Merge MAG table with sample/environmental data
mag_merged = mag_clean.merge(sample_table, on='sample_id', how='left')

# Filter for lakes/ponds in Sweden or Finland
mag_lakes = mag_merged[
    mag_merged['environment (feature)'].str.contains('lake|pond', case=False, na=False) &
    mag_merged['geographic location (country and/or sea)'].str.contains('Sweden|Finland', case=False, na=False)
].copy()

# Filter out rows without nitrogen data
mag_final = mag_lakes.dropna(subset=['ammonium', 'nitrite', 'nitrate'])

# Output counts for confirmation
print(f"Total MAGs: {len(mag_table)}")
print(f"MAGs with nitrogen data in lakes/ponds in Sweden or Finland: {len(mag_final)}")

# Optional: check the first few rows
print(mag_final.head())

# Save filtered table with path included
mag_final.to_csv("MAGs_lakes_Sweden_Finland_nitrogen_with_path.csv", index=False)