# PMB SMART
## Sistem Prediksi Penerimaan Mahasiswa Baru Berbasis Artificial Intelligence

### Deskripsi
PMB SMART merupakan aplikasi berbasis web yang menggunakan Artificial Intelligence untuk memprediksi kemungkinan penerimaan calon mahasiswa baru berdasarkan nilai rapor, skor tes, dan nilai wawancara.

### Fitur Utama
- Input nilai rapor calon mahasiswa.
- Input skor tes.
- Input nilai wawancara.
- Prediksi hasil penerimaan mahasiswa.
- Menampilkan probabilitas prediksi.
- Menyimpan riwayat hasil prediksi.
- Melihat dan menghapus riwayat prediksi.

### Teknologi yang Digunakan
- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- SQLite
- HTML, CSS, dan JavaScript

### Struktur Proyek
- `app.py` – Menjalankan aplikasi Flask dan API.
- `train_model.py` – Melatih model Machine Learning.
- `model_pmb.joblib` – Model hasil pelatihan.
- `templates/` – File tampilan aplikasi.
- `requirements.txt` – Daftar library yang dibutuhkan.

### Cara Menjalankan
1. Clone repository.
2. Buat dan aktifkan virtual environment.
3. Install library dengan `pip install -r requirements.txt`.
4. Jalankan model dengan `python train_model.py` jika model belum tersedia.
5. Jalankan aplikasi dengan `python app.py`.
6. Buka `http://127.0.0.1:5000/` di browser.

### Catatan
Proyek ini merupakan simulasi pembelajaran Artificial Intelligence dan menggunakan data simulasi, bukan sistem seleksi penerimaan mahasiswa resmi.
