# Tugas 04: Validasi Model k-NN

Evaluasi performa model k-NN pada dataset Titanic (`data/titanic.csv`, `data/titanic_test.csv`, `data/titanic_testlabel.csv`) menggunakan tiga metode validasi: Hold-out, K-Fold Cross Validation, dan Leave-One-Out (LOO).

## Daftar Script (`jawaban/`)
1. `01_load_dataset.py` — Memuat dataset Titanic
2. `02_validation_methods.py` — Pengenalan skema validasi
3. `03_train_data_fitur.py` — Ekstraksi fitur data
4. `04_label_target.py` — Ekstraksi label target
5. `05_normalisasi_train_minmax.py` — Normalisasi Min-Max data latih
6. `06_normalisasi_test_minmax.py` — Normalisasi Min-Max data uji
7. `07a_knn_holdout.py` — Validasi k-NN dengan metode Hold-out
8. `07b_knn_kfold.py` — Validasi k-NN dengan metode K-Fold
9. `07c_knn_loo.py` — Validasi k-NN dengan metode Leave-One-Out
10. `07_knn_validation.py` — Ringkasan perbandingan hasil validasi

## Cara Menjalankan
```powershell
cd jawaban
py 07_knn_validation.py
```
