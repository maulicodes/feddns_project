import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from imblearn.combine import SMOTETomek

print("==========================================")
print("   Pearson Selection & SMOTE-Tomek Pipeline ")
print("==========================================")

# 1. Load the cleaned numerical features
df = pd.read_csv("processed_data/clean_dns_features.csv")

# Assume the last column is our attack label target (0 = Benign, 1 = Attack)
# If your target column has a specific name, change 'feature_6' to that name
X = df.iloc[:, :-1]
y = df.iloc[:, -1]

# Ensure binary target integers
y = y.apply(lambda val: 1 if val > 0 else 0)

# 2. Pearson Correlation Selection
print("[1/4] Calculating Pearson Correlation Matrix...")
correlations = X.apply(lambda col: col.corr(y)).abs()

# Keep features with correlation >= 0.05
threshold = 0.05
selected_features = correlations[correlations >= threshold].index.tolist()

if len(selected_features) == 0:
    print("Warning: Correlation threshold too high. Retaining all features.")
    selected_features = X.columns.tolist()

X_selected = X[selected_features]
print(f"Retained {len(selected_features)} features after Pearson Correlation filtering.")

# 3. Train/Test Split & Normalization
print("[2/4] Performing 80/20 Train/Test Split & Z-Score Normalization...")
X_train, X_test, y_train, y_test = train_test_split(
    X_selected, y, test_size=0.20, random_state=42, stratify=y
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 4. Apply SMOTE-Tomek
print("[3/4] Running SMOTE-Tomek Resampling...")
print(f"Original Training Class Distribution: {dict(pd.Series(y_train).value_counts())}")

smote_tomek = SMOTETomek(random_state=42)
X_train_balanced, y_train_balanced = smote_tomek.fit_resample(X_train_scaled, y_train)

print(f"Balanced Training Class Distribution: {dict(pd.Series(y_train_balanced).value_counts())}")

# 5. Export NumPy Tensors for Deep Neural Network
print("[4/4] Exporting processed matrices to disk...")
np.save("processed_data/X_train_balanced.npy", X_train_balanced)
np.save("processed_data/y_train_balanced.npy", y_train_balanced)
np.save("processed_data/X_test.npy", X_test_scaled)
np.save("processed_data/y_test.npy", y_test.to_numpy())

print("==========================================")
print("Pipeline Complete! Saved files in processed_data/")
print("==========================================")
