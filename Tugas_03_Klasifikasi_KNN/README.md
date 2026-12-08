# Tugas 03: Klasifikasi k-NN

Implementasi klasifikasi penumpang Titanic (`data/titanic.csv`, `data/titanic_test.csv`, `data/titanic_testlabel.csv`) menggunakan algoritma k-Nearest Neighbors (k-NN) dengan normalisasi Min-Max dan evaluasi error ratio.

## Daftar Script (`jawaban/`)
1. `01_load_dataset.py` — Memuat dataset latih
2. `02_load_test_dataset.py` — Memuat dataset uji
3. `03_train_data_fitur.py` — Ekstraksi fitur data latih
4. `04_test_data_fitur.py` — Ekstraksi fitur data uji
5. `05_train_label.py` — Mengambil label data latih
6. `06_test_label.py` — Mengambil label data uji
7. `07_normalisasi_train_minmax.py` — Normalisasi Min-Max data latih
8. `08_normalisasi_test_minmax.py` — Normalisasi Min-Max data uji
9. `09_knn_classification.py` — Klasifikasi k-NN
10. `10_precision_error_ratio.py` — Perhitungan precision dan error ratio

## Cara Menjalankan
```powershell
cd jawaban
py 01_load_dataset.py
```
