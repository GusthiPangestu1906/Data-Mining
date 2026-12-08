# Tugas 06: Komparasi k-NN & Decision Tree (Heart Disease)

Studi komparasi performa klasifikasi antara k-NN (`k=1`, `k=5`, `k=9`) dan Decision Tree pada dataset penyakit jantung (`data/heart.csv`) menggunakan berbagai skema validasi.

## Daftar Script (`jawaban/`)
- `data_loader.py` — Helper loader dan encoding `heart.csv`
1. `01_load_dan_encoding.py` — Memuat dataset dan melakukan encoding fitur kategorikal
2. `02_normalisasi_data.py` — Normalisasi fitur numerik
3. `03_model_klasifikasi.py` — Pelatihan dan perbandingan awal k-NN vs Decision Tree (split 70:30)
4. `04_skema_validasi.py` — Pengujian berbagai skema validasi (Hold-out, K-Fold, LOO)
5. `05_evaluasi_error_ratio.py` — Evaluasi akurasi dan error ratio seluruh kombinasi model & validasi

## Cara Menjalankan
```powershell
cd jawaban
py 05_evaluasi_error_ratio.py
```
