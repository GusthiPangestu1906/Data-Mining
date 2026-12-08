# Tugas 11: Association Rule Mining (Apriori)

Pencarian aturan asosiasi (Market Basket Analysis) pada transaksi negara **Portugal** (`data/transaction.csv`) menggunakan algoritma Apriori (`min_support=0.2`, `min_confidence=0.7`) dengan library `mlxtend`.

## Daftar Script (`jawaban/`)
- `data_loader.py` — Helper loader `transaction.csv`
1. `01_load_dataset.py` — Memuat dan menampilkan dataset
2. `02_filter_portugal.py` — Mengambil data transaksi negara Portugal
3. `03_transaksi_stockcode.py` — Membentuk matriks transaksi one-hot encoded (`InvoiceNo` x `StockCode`)
4. `04_association_rules.py` — Mencari frequent itemsets dan association rules

## Cara Menjalankan
```powershell
cd jawaban
py 04_association_rules.py
```
