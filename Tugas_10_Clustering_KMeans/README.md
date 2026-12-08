# Tugas 10: K-Means Clustering

Pengelompokan negara berdasarkan rata-rata `Qty` per transaksi (`data/transaction.csv`) menggunakan K-Means (`k=3`) dengan 10 kali iterasi dan pemilihan model dengan SSE (inertia) terkecil.

## Daftar File (`jawaban/`)
- `data_loader.py` — Helper loader `transaction.csv`
1. `01_load_dataset.py` — Memuat dataset transaksi
2. `02_kemunculan_negara.py` — Menampilkan daftar dan frekuensi negara
3. `03_rata_qty_per_transaksi.py` — Menghitung rata-rata `Qty` per transaksi untuk tiap negara
4. `04_kmeans_10_iterasi.py` — Menjalankan K-Means sebanyak 10 iterasi
5. `05_cluster_sse_terkecil.py` — Memilih model cluster dengan SSE terkecil
6. `06_posisi_centroid.py` — Menentukan posisi centroid tiap cluster
7. `07_pengurutan_centroid.py` — Mengurutkan centroid secara ascending
8. `08_pengelompokan_kategori_negara.py` — Mengelompokkan kategori negara berdasarkan cluster
9. `09_visualisasi_cluster.py` — Visualisasi hasil clustering (`hasil_clustering_m10.png`)

## Cara Menjalankan
```powershell
cd jawaban
py 09_visualisasi_cluster.py
```
