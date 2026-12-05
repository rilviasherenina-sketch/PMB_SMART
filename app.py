
from flask import Flask, request, jsonify, render_template
import joblib
import numpy as np
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)

# Memuat model AI
model = joblib.load("model_pmb.joblib")

# Nama database
DB_NAME = "log_pmb.db"


# 1. Membuat database
def init_db():
    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS log_pmb (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            waktu TEXT,
            nilai_rapor REAL,
            skor_tes REAL,
            nilai_wawancara REAL,
            prediksi INTEGER,
            probabilitas REAL
        )
    """)

    conn.commit()
    conn.close()


# 2. Menyimpan riwayat prediksi
def log_prediction(data, prediksi, probabilitas):
    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
        INSERT INTO log_pmb
        (waktu, nilai_rapor, skor_tes,
         nilai_wawancara, prediksi, probabilitas)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        datetime.now().isoformat(),
        data["nilai_rapor"],
        data["skor_tes"],
        data["nilai_wawancara"],
        prediksi,
        probabilitas
    ))

    conn.commit()
    conn.close()


# 3. Halaman utama
@app.route("/")
def home():
    return render_template("index.html")


# 4. Halaman riwayat prediksi
@app.route("/riwayat")
def riwayat():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row

    data = conn.execute("""
        SELECT * FROM log_pmb
        ORDER BY id DESC
    """).fetchall()

    conn.close()

    return render_template("riwayat.html", data=data)

@app.route("/api/riwayat")
def api_riwayat():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row

    data = conn.execute("""
        SELECT * FROM log_pmb
        ORDER BY id DESC
    """).fetchall()

    conn.close()

    return jsonify([dict(item) for item in data])


# 5. Endpoint prediksi AI
@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Data JSON tidak valid"}), 400

    try:
        nilai_rapor = float(data["nilai_rapor"])
        skor_tes = float(data["skor_tes"])
        nilai_wawancara = float(data["nilai_wawancara"])

        if not all(0 <= nilai <= 100 for nilai in [
            nilai_rapor,
            skor_tes,
            nilai_wawancara
        ]):
            return jsonify({
                "error": "Semua nilai harus antara 0 sampai 100"
            }), 400

    except (KeyError, TypeError, ValueError):
        return jsonify({
            "error": "Masukkan ketiga nilai dengan benar"
        }), 400

    fitur = np.array([[
        nilai_rapor,
        skor_tes,
        nilai_wawancara
    ]])

    prediksi = int(model.predict(fitur)[0])
    probabilitas = float(model.predict_proba(fitur)[0][1])

    label = "Lolos" if prediksi == 1 else "Tidak Lolos"

    # Simpan hasil ke database
    log_prediction({
        "nilai_rapor": nilai_rapor,
        "skor_tes": skor_tes,
        "nilai_wawancara": nilai_wawancara
    }, prediksi, probabilitas)

    return jsonify({
        "prediksi": prediksi,
        "label": label,
        "probabilitas": round(probabilitas, 3),
        "persentase": round(probabilitas * 100, 2)
    })

# Menghapus semua riwayat prediksi
@app.route("/hapus-riwayat", methods=["POST"])
def hapus_riwayat():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("DELETE FROM log_pmb")
    conn.commit()
    conn.close()

    return jsonify({
        "message": "Semua riwayat berhasil dihapus"
    })


# 6. Inisialisasi database
init_db()


# 7. Menjalankan aplikasi
if __name__ == "__main__":
    app.run(debug=True, port=5000)
