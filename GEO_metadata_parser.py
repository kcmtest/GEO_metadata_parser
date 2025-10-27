# check_file.py
import re
import pandas as pd
import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: python check_file.py <GSE_series_matrix.txt> [field1 field2 ...]")
        print("Example: python check_file.py GSE159907_series_matrix.txt geo_accession title source_name_ch1 characteristics_ch1")
        sys.exit(1)

    file_path = sys.argv[1]
    default_fields = ['geo_accession', 'title', 'description', 'characteristics_ch1']
    requested_fields = sys.argv[2:] if len(sys.argv) > 2 else default_fields

    multi_line_fields = {'characteristics_ch1', 'description', 'data_processing'}
    sample_data = {field: [] for field in requested_fields}

    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            line = line.strip()
            if not line.startswith('!Sample_'):
                continue

            # Robustly split field name and values (handles tabs/spaces)
            match = re.match(r'^(!Sample_\w+)\s+(.+)$', line)
            if not match:
                continue

            raw_key = match.group(1)
            value_str = match.group(2)
            key = raw_key.replace('!Sample_', '')

            if key not in sample_data:
                continue

            # Extract 
            values = re.findall(r'"([^"]*)"', value_str)
            if not values:
                continue

            if key in multi_line_fields:
                sample_data[key].extend(values)
            else:
                if not sample_data[key]:
                    sample_data[key] = values

    # find n 
    n_samples = 0
    if 'geo_accession' in sample_data and sample_data['geo_accession']:
        n_samples = len(sample_data['geo_accession'])
    else:
        lengths = [len(v) for v in sample_data.values() if v]
        n_samples = max(lengths) if lengths else 0

    print(f" found {n_samples} samples.")
    for field, vals in sample_data.items():
        print(f"   {field}: {len(vals)} values")

    # Parse 
    extra_cols = {}
    if 'characteristics_ch1' in sample_data:
        char_vals = sample_data['characteristics_ch1']
        if len(char_vals) == 2 * n_samples:
            extra_cols['disease_state'] = [v.split(':', 1)[-1].strip() for v in char_vals[:n_samples]]
            extra_cols['tissue'] = [v.split(':', 1)[-1].strip() for v in char_vals[n_samples:]]

    #  DataFrame
    df_data = {}
    for field in requested_fields:
        vals = sample_data[field]
        if len(vals) == n_samples:
            df_data[field] = vals
        else:
            # 
            padded = (vals + [''] * n_samples)[:n_samples]
            df_data[field] = padded

    df = pd.DataFrame(df_data)
    for col, vals in extra_cols.items():
        df[col] = vals

    output = file_path.replace('.txt', '_metadata.csv')
    df.to_csv(output, index=False)
    print(f"\n Saved {len(df)} samples to: {output}")
    print("Columns:", list(df.columns))

if __name__ == "__main__":
    main()