# GEO Metadata Parser

A lightweight, flexible Python script to extract and parse sample-level metadata from **GEO (Gene Expression Omnibus) Series Matrix files** (e.g., `GSE159907_series_matrix.txt`). Designed especially for **Illumina methylation array studies** (like 450k/EPIC), but works with any GEO platform.

## Features

- Extract any `!Sample_...` field (e.g., `geo_accession`, `title`, `source_name_ch1`, `characteristics_ch1`)
- Automatically parse structured characteristics like:
  - `disease state: Diagnosis` → `disease_state = "Diagnosis"`
  - `tissue: Bone marrow` → `tissue = "Bone marrow"`
- Handles **multi-line fields** (common in GEO)
- Outputs a clean **CSV table** ready for downstream analysis (e.g., in R `minfi` or Python `methylprep`)
- No dependencies beyond `pandas`

##  Usage

### 1. Download a GEO Series Matrix File
From a GEO page (e.g., [GSE159907](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE159907)):
- Download: `GSE159907_series_matrix.txt.gz`
- Extract to get `GSE159907_series_matrix.txt`

### 2. Run the Parser
```bash
python check_file.py GSE159907_series_matrix.txt geo_accession title source_name_ch1 molecule_ch1 characteristics_ch1