# PMB SMART
### Sistem Prediksi Penerimaan Mahasiswa Baru Berbasis Artificial Intelligence

PMB SMART adalah aplikasi web pembelajaran yang memprediksi kemungkinan penerimaan calon mahasiswa berdasarkan nilai rapor, skor tes, dan nilai wawancara.

> **Catatan:** Proyek ini menggunakan data simulasi untuk keperluan pembelajaran. Hasil prediksi bukan keputusan penerimaan resmi dan tidak boleh menjadi satu-satunya dasar pengambilan keputusan.

## Tampilan dan Dokumentasi

### Arsitektur Sistem
![Arsitektur PMB SMART](arsitektur.svg)

### Alur Prediksi
![Alur prediksi PMB SMART](alur-prediksi.svg)

## Fitur
- Input nilai rapor, skor tes, dan nilai wawancara.
- Menampilkan hasil prediksi dan probabilitas.
- Menyimpan hasil prediksi ke database SQLite.
- Menampilkan riwayat prediksi.
- Menghapus seluruh riwayat prediksi.

## Teknologi
- Python
- Flask
- Scikit-learn
- Joblib
- SQLite
- HTML, CSS, dan JavaScript

## Struktur Berkas Utama
```text
PMB_SMART/
├── app.py
├── train_model.py
├── model_pmb.joblib
├── requirements.txt
├── templates/
│   ├── index.html
│   └── riwayat.html
└── README.md
```

## Cara Menjalankan
Pastikan Python sudah terpasang, lalu jalankan perintah berikut dari folder proyek:

```bash
pip install -r requirements.txt
python app.py
```

Buka alamat berikut di browser:

```text
http://127.0.0.1:5000/
```

Jika ingin melatih ulang model, jalankan:

```bash
python train_model.py
```

## Catatan Pengembangan
- `app.py` menjalankan aplikasi Flask, menangani prediksi, dan menyediakan API riwayat.
- `train_model.py` melatih model Machine Learning.
- `model_pmb.joblib` menyimpan model yang digunakan aplikasi.
- `templates/` berisi halaman antarmuka aplikasi.
- Database `log_pmb.db` dibuat secara lokal oleh aplikasi dan tidak perlu diunggah ke repository.

## Pengembang
Proyek praktikum Artificial Intelligence — PMB SMART.

## Dokumentasi API

| Endpoint | Method | Fungsi |
|---|---|---|
| `/` | GET | Menampilkan halaman utama |
| `/predict` | POST | Memproses prediksi penerimaan mahasiswa |
| `/api/riwayat` | GET | Mengambil riwayat prediksi dalam format JSON |
| `/hapus-riwayat` | POST | Menghapus seluruh riwayat prediksi |

## Pengujian Sistem

Pengujian dilakukan menggunakan data simulasi untuk memastikan sistem dapat menerima input, menghasilkan prediksi, menampilkan probabilitas, dan menyimpan hasil ke database SQLite.

## Pengembangan Selanjutnya

- Menggunakan dataset penerimaan mahasiswa yang lebih besar dan representatif.
- Melakukan evaluasi model dengan metrik klasifikasi.
- Mengembangkan dashboard untuk analisis hasil prediksi.

- ## Screenshot Aplikasi

### Halaman Utama
![Halaman Utama](tampilan-utama.png)

### Hasil Prediksi
![Hasil Prediksi](hasil-prediksi.png)

### Riwayat Prediksi
![Riwayat Prediksi](riwayat-prediksi.png)
