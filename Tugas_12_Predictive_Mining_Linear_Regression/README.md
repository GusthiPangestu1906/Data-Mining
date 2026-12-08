# Tugas 12: Predictive Mining (Linear Regression)

Analisis tren bulanan `TotalQty` negara **Germany** pada tahun **2011** (`data/transaction.csv`) dan prediksi `PredictedQty` untuk bulan **Januari 2012** menggunakan Linear Regression.

## Daftar File (`jawaban/`)
- `data_loader.py` — Helper loader `transaction.csv`
1. `01_load_dataset.py` — Memuat dataset transaksi
2. `02_data_germany_2011.py` — Filter data negara Germany tahun 2011 beserta ekstraksi `month` & `year`
3. `03_total_qty_per_bulan.py` — Agregasi `TotalQty` per bulan (1–12)
4. `04_visualisasi_total_qty.py` — Visualisasi pergerakan `TotalQty` (`hasil_pergerakan_total_qty.png`)
5. `05_predicted_qty_januari_2012.py` — Pelatihan Linear Regression, perhitungan MSE, dan prediksi Januari 2012 (`hasil_prediksi_linear_reg.png`)

## Cara Menjalankan
```powershell
cd jawaban
py 05_predicted_qty_januari_2012.py
```
