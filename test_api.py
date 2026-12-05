import requests

test_cases = [
    {"nilai_rapor": 95, "skor_tes": 92, "nilai_wawancara": 94},
    {"nilai_rapor": 55, "skor_tes": 50, "nilai_wawancara": 52},
    {"nilai_rapor": 78, "skor_tes": 75, "nilai_wawancara": 80}
]

print("=== PENGUJIAN API PMB SMART ===")

for nomor, kasus in enumerate(test_cases, start=1):
    response = requests.post(
        "http://127.0.0.1:5000/predict",
        json=kasus
    )

    print(f"\nPengujian {nomor}")
    print("Data:", kasus)
    print("Status HTTP:", response.status_code)
    print("Hasil:", response.json())