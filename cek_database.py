import sqlite3

conn = sqlite3.connect("log_pmb.db")

data = conn.execute("""
SELECT * FROM log_pmb
ORDER BY id DESC
""").fetchall()

print("=== DATA RIWAYAT PREDIKSI ===")

for item in data:
    print(item)

print("\nJumlah data:", len(data))

conn.close()