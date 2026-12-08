# Tugas 09: Hierarchical Clustering (Average Linkage)

Pengelompokan negara berdasarkan jumlah transaksi pada dataset transaksi ritel (`data/transaction.csv`) menggunakan metode Agglomerative Hierarchical Clustering (`linkage="average"`, `k=3`).

## Daftar File (`jawaban/`)
- `data_loader.py` — Helper loader `transaction.csv`
1. `01_load_dataset.py` — Memuat dataset transaksi
2. `02_kemunculan_negara.py` — Menghitung kemunculan negara
3. `03_jumlah_transaksi_per_negara.py` — Menghitung jumlah transaksi unik (`InvoiceNo`) per negara
4. `04_clustering_average_linkage.py` — Clustering Average Linkage dengan `k=3`
5. `05_posisi_centroid.py` — Menghitung posisi centroid tiap cluster
6. `06_pengurutan_centroid.py` — Mengurutkan centroid secara ascending
7. `07_pengelompokan_kategori_negara.py` — Kategorisasi negara (Rendah, Sedang, Tinggi)
8. `08_visualisasi_cluster.py` — Visualisasi hasil clustering (`hasil_clustering_m9.png`)

## Cara Menjalankan
```powershell
cd jawaban
py 08_visualisasi_cluster.py
```
