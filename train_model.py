
# ==========================================
# SISTEM INFORMASI PENERIMAAN MAHASISWA BARU
# PMB SMART - Pelatihan Model ANN
# ==========================================

import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report


# 1. MENYIAPKAN DATASET

# Fitur: [nilai_rapor, skor_tes, nilai_wawancara]

X = np.array([
    [90, 88, 92],
    [85, 82, 86],
    [78, 80, 82],
    [92, 90, 88],
    [88, 85, 90],
    [80, 78, 85],
    [95, 92, 94],
    [82, 85, 80],
    [87, 90, 85],
    [76, 82, 80],
    [91, 86, 89],
    [84, 88, 82],
    [79, 76, 81],
    [86, 83, 88],
    [93, 89, 91],
    [55, 60, 58],
    [60, 55, 62],
    [65, 68, 60],
    [50, 52, 55],
    [58, 62, 54],
    [68, 60, 65],
    [45, 50, 48],
    [62, 58, 60],
    [70, 65, 62],
    [52, 57, 50],
    [64, 63, 58],
    [48, 55, 52],
    [67, 62, 68],
    [57, 60, 56],
    [60, 65, 58]
])


# 2. MENYIAPKAN LABEL

# 0 = Tidak Lolos
# 1 = Lolos

y = np.array([
    1, 1, 1, 1, 1,
    1, 1, 1, 1, 1,
    1, 1, 1, 1, 1,
    0, 0, 0, 0, 0,
    0, 0, 0, 0, 0,
    0, 0, 0, 0, 0
])


# 3. MEMBAGI DATA TRAINING DAN TESTING

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)


# 4. MEMBUAT MODEL ANN

model = Pipeline([
    ("scaler", StandardScaler()),
    ("mlp", MLPClassifier(
        hidden_layer_sizes=(8,),
        activation="relu",
        max_iter=3000,
        random_state=42
    ))
])


# 5. MELATIH MODEL

model.fit(X_train, y_train)


# 6. MENGUJI MODEL

y_pred = model.predict(X_test)

akurasi = accuracy_score(y_test, y_pred)

print("====================================")
print(" HASIL PELATIHAN MODEL PMB SMART")
print("====================================")

print(f"Jumlah data training : {len(X_train)}")
print(f"Jumlah data testing  : {len(X_test)}")
print(f"Akurasi model        : {akurasi * 100:.2f}%")

print("\nLaporan Klasifikasi:")
print(classification_report(
    y_test,
    y_pred,
    labels=[0, 1],
    target_names=["Tidak Lolos", "Lolos"],
    zero_division=0
))


# 7. MENYIMPAN MODEL

joblib.dump(model, "model_pmb.joblib")

print("====================================")
print("Model berhasil disimpan!")
print("Nama file: model_pmb.joblib")
print("====================================")
