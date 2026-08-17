import os
import pandas as pd
import numpy as np

print("==========================================")
print("  DNS Log Cleaning & Feature Extraction   ")
print("==========================================")

 # Locate file path
dns_path = "dns.log"
if not os.path.exists(dns_path):
    # Check if inside a data folder
    dns_path = os.path.join("data", "dns.log")

print(f"[1/4] Reading {dns_path}...")

 # Load Zeek/CIC TSV log, skipping comment lines starting with '#'
try:
    df = pd.read_csv(dns_path, sep="\t", comment="#", header=None, low_memory=False)
except Exception as e:
    # If the log uses standard comma separation
    df = pd.read_csv(dns_path, comment="#", header=None, low_memory=False)

print(f"Raw shape: {df.shape[0]} rows, {df.shape[1]} columns")

#  Clean Missing Values & Duplicates
print("[2/4] Dropping empty entries and duplicate rows...")
df = df.dropna(how='all').drop_duplicates()

#  Feature Extraction: Isolate Numeric Attributes
print("[3/4] Filtering numerical features for Pearson Correlation...")

# Select only numeric columns
numeric_df = df.select_dtypes(include=[np.number])

# If column names are numeric, re-index them nicely
numeric_df.columns = [f"feature_{i}" for i in range(numeric_df.shape[1])]

print(f"Cleaned Numeric Shape: {numeric_df.shape[0]} rows, {numeric_df.shape[1]} columns")

#  Save Cleaned Matrix to Disk
os.makedirs("processed_data", exist_ok=True)
output_path = "processed_data/clean_dns_features.csv"
numeric_df.to_csv(output_path, index=False)

print(f"[4/4] Success! Saved cleaned features to {output_path}")
print("==========================================")
