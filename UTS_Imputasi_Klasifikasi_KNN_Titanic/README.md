# UTS: Imputasi & Klasifikasi k-NN Titanic

Penyelesaian Ujian Tengah Semester (UTS) menggunakan dataset Titanic (`data/titanic.csv`, `data/titanic_test.csv`, `data/titanic_testlabel.csv`) dengan dua tahap utama: imputasi missing value `Age` menggunakan k-NN dan klasifikasi target `Survived`.

## Daftar Script (`jawaban/`)
- `data_loader.py` — Helper loader dataset Titanic
1. `01_load_dataset.py` s/d `09_pengisian_missing_value_age.py` — Ekstraksi fitur, normalisasi, dan imputasi nilai `Age` yang hilang dengan k-NN
2. `10_load_test_dataset.py` s/d `19_hitung_error_ratio.py` — Normalisasi fitur klasifikasi, prediksi `Survived` dengan k-NN, serta perhitungan jumlah error dan error ratio

## Cara Menjalankan
```powershell
cd jawaban
py 09_pengisian_missing_value_age.py
py 19_hitung_error_ratio.py
```
