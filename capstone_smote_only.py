# capstone_smote_only.py
# ----------------------------------------
# Training model machine learning untuk proyek Telco
# Menggunakan RandomForest + SMOTE
# Hasil training disimpan dalam telco_model.joblib
# ----------------------------------------

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

from sklearn.model_selection import train_test_split, learning_curve, cross_val_score
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from imblearn.over_sampling import SMOTE

sns.set(style="whitegrid")

# ========================================
# 1. SETUP DATASET
# ========================================

# Ganti path dataset sesuai komputer kamu
DATASET_PATH = "ac-01_telco_customer_behavior_mock_data.csv"

print("Loading dataset...")
df = pd.read_csv(DATASET_PATH)
print("Dataset loaded:", df.shape)
print(df.head())

# Cek basic info
df.info()
print(df.describe())

# Missing value check
print("\nMissing Values:\n", df.isnull().sum())

# ========================================
# 2. ENCODING KATEGORI
# ========================================

categorical_cols = df.select_dtypes(include=['object']).columns
label_encoders = {}

print("\nEncoding categorical columns...")
for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = le

print("Encoding done.")

# ========================================
# 3. SPLIT DATA
# ========================================

# Pastikan target benar
TARGET = "target_offer"

X = df.drop(TARGET, axis=1)
y = df[TARGET]

print("\nDistribusi target sebelum split:")
print(y.value_counts())

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("\nTrain:", X_train.shape, "Test:", X_test.shape)

# ========================================
# 4. HANDLE MISSING VALUE
# ========================================

imputer = SimpleImputer(strategy="median")

X_train = pd.DataFrame(imputer.fit_transform(X_train), columns=X.columns)
X_test = pd.DataFrame(imputer.transform(X_test), columns=X.columns)

# ========================================
# 5. HANDLE IMBALANCE (SMOTE)
# ========================================

print("\nBefore SMOTE:", y_train.value_counts())

smote = SMOTE(random_state=42)
X_train_resampled, y_train_resampled = smote.fit_resample(X_train, y_train)

print("\nAfter SMOTE:", y_train_resampled.value_counts())

# ========================================
# 6. TRAIN RANDOM FOREST
# ========================================

print("\nTraining RandomForest model...")

model = RandomForestClassifier(
    n_estimators=300,
    random_state=42,
    class_weight="balanced"
)

model.fit(X_train_resampled, y_train_resampled)

# ========================================
# 7. EVALUASI MODEL
# ========================================

y_pred = model.predict(X_test)

print("\n=== Evaluation Result ===")
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

cm = confusion_matrix(y_test, y_pred)
print("\nConfusion Matrix:\n", cm)

# ========================================
# 8. CROSS VALIDATION
# ========================================

print("\nPerforming Cross Validation...")
scores = cross_val_score(model, X, y, cv=5)
print("CV Mean Accuracy:", scores.mean())

# ========================================
# 9. FEATURE IMPORTANCE
# ========================================

fi = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
}).sort_values(by="Importance", ascending=False)

print("\nTop Feature Importance:")
print(fi.head(10))

# ========================================
# 10. SAVE MODEL
# ========================================

OUTPUT_MODEL = "telco_model.joblib"
joblib.dump(model, OUTPUT_MODEL)

print(f"\nModel saved as {OUTPUT_MODEL}")
print("Training complete.")
