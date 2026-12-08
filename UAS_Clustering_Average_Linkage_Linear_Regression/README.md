# UAS: Hierarchical Clustering (Average Linkage) & Predictive Mining (Linear Regression)

Penyelesaian Ujian Akhir Semester (UAS) pada dataset `data/transaction.csv` tahun **2011**: melakukan clustering bulanan (bulan 1–12) jumlah transaksi per negara dengan Average Linkage (`k=3`), mengekstrak centroid cluster transaksi tinggi (`transaksi_tinggi[i]`), dan memprediksi nilainya untuk bulan **Januari 2012** menggunakan Linear Regression.

## Daftar File (`jawaban/`)
- `data_loader.py` — Helper loader `transaction.csv`
1. `01_load_dataset.py` — Memuat dan menampilkan dataset
2. `02_data_2011.py` — Mengambil fitur `InvoiceNo`, `Country`, `month`, `year` untuk tahun 2011
3. `03_data_bulan.py` — Mengambil `data_bulan` secara iteratif untuk bulan 1–12
4. `04_transaksi_per_negara.py` — Menghitung banyaknya transaksi (`InvoiceNo` unik) tiap negara per bulan
5. `05_clustering_average_linkage.py` — Clustering Average Linkage (`k=3`) per bulan
6. `06_posisi_centroid.py` — Menentukan posisi centroid tiap cluster
7. `07_pengurutan_centroid.py` — Mengurutkan posisi centroid secara ascending
8. `08_transaksi_tinggi.py` — Mengambil centroid indeks terakhir (`transaksi_tinggi[i]`) beserta negara di dalamnya
9. `09_visualisasi_transaksi_tinggi.py` — Visualisasi pergerakan `transaksi_tinggi` bulan 1–12 (`hasil_pergerakan_transaksi_tinggi.png`)
10. `10_predicted_val_januari_2012.py` — Prediksi nilai transaksi tinggi bulan Januari 2012 (`x=13`) dengan Linear Regression (`hasil_prediksi_linear_reg.png`)

## Cara Menjalankan
```powershell
cd jawaban
py 08_transaksi_tinggi.py
py 10_predicted_val_januari_2012.py
```
