# Tugas 13: Text Mining & Information Retrieval

Implementasi Text Mining dan temu kembali informasi pada 50 dokumen berita berbahasa Indonesia (`data/data1.txt` s/d `data50.txt` dan `data/label.csv`) menggunakan **Sastrawi** dan **NLTK**, serta evaluasi metrik **Precision** dan **Recall**.

## Daftar File (`jawaban/`)
- `text_processor.py` — Modul helper pembacaan dokumen, preprocessing (case folding, hapus angka & tanda baca, filtering, stemming Sastrawi, tokenizing NLTK), dan pembacaan label
1. `01_baca_data.py` — Membaca `data1.txt` s/d `data50.txt`
2. `02_keywords_preprocessing.py` — Tokenizing, filtering, dan stemming pada 50 dokumen
3. `03_scores_term_frequency.py` — Menghitung TF dan menyaring keyword dengan skor $\ge 50\%$ TF tertinggi
4. `04_query_processing.py` — Preprocessing query *"pertumbuhan ekonomi, perkembangan pasar dan pergerakan harga saham"* (kategori `"ekonomi"`)
5. `05_ranking_dokumen.py` — Pencarian dan perankingan Top 10 dokumen (`rankdocs`)
6. `06_baca_label.py` — Membaca dan menampilkan distribusi kategori pada `label.csv`
7. `07_recall_precision.py` — Menghitung Recall & Precision untuk Rank 1–10
8. `08_visualisasi_recall_precision.py` — Visualisasi kurva Precision & Recall (`grafik_precision_recall.png`)

## Cara Menjalankan
```powershell
cd jawaban
py 07_recall_precision.py
py 08_visualisasi_recall_precision.py
```
