# Nitrogen Fixation in Nordic Lakes

## Overview
This repository contains code and data from a bioinformatics project investigating how nitrogen compounds relate to microbial (diazotroph) diversity in Scandinavian lake environments.

The project focuses on linking environmental measurements (ammonia, nitrite, nitrate) with metagenome-assembled genomes (MAGs) across samples from Sweden and Finland.

Note: This is **not the complete project**. The core metagenomic processing was performed using external tools (see below). This repository contains my own downstream data processing, filtering, and visualization scripts.

---

## Background
The goal of this project is to explore **functional redundancy of nitrogen fixation across environmental gradients**, i.e. whether different microbial communities perform similar ecological roles under varying nitrogen conditions.

---

## Data
- `MAGs_lakes_Sweden_Finland_trimmed_with_accession.csv`  
  Processed dataset containing MAGs and associated environmental metadata for lakes and ponds in Sweden and Finland.

> Source: https://figshare.scilifelab.se/articles/dataset/StratFreshDB_v1_0/13005311?utm_source=chatgpt.com&file=25472369

## Files

### Scripts
- `X_MAG_filter.py`  
  Initial filtering and merging of MAG data with environmental metadata.

- `X_MAG_filter2.py`  
  Additional/extended filtering and cleaning steps.  

- `Y_MAG_extractor.py`  
  Extracts relevant subsets of MAGs for downstream analysis.  

- `Z_plot_ammonia_nitrogen.py`  
  Generates plots relating nitrogen compounds (e.g. ammonia) to MAG-related variables.

### Other
- `README.md` – Project documentation

---

## Important note on methodology
The **primary metagenomic analysis** (assembly, binning, annotation, etc.) was not performed in this repository.

It was carried out using:
- **SqueezeMeta** (developed by the :contentReference[oaicite:0]{index=0} group)

This repository focuses on:
- downstream data handling  
- filtering  
- analysis  
- visualization  

## Environment / Setup
Most of this code was written and run in:

- WSL (Windows Subsystem for Linux)

Note: The environment setup is not fully reproducible here, and parts of the workflow were developed interactively.  


## Usage
Run scripts individually depending on the step:

```bash
python X_MAG_filter.py
python X_MAG_filter2.py
python Y_MAG_extractor.py
python Z_plot_ammonia_nitrogen.py
