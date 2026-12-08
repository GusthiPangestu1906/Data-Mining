# Web Data Mining (WDM)

Kumpulan praktikum, tugas, UTS, dan UAS mata kuliah Web Data Mining menggunakan Python:

1. **EDA & Visualisasi Data Titanic** ([`Tugas_01_EDA_Visualisasi_Titanic/`](Tugas_01_EDA_Visualisasi_Titanic/))
   - *Exploratory Data Analysis, fitur `relatives`, distribusi `Pclass` & `Sex`, visualisasi survival*
   - Output visualisasi: [`visualisasi_no9_sex_survived.png`](Tugas_01_EDA_Visualisasi_Titanic/output/visualisasi_no9_sex_survived.png), [`visualisasi_no10_age_survived.png`](Tugas_01_EDA_Visualisasi_Titanic/output/visualisasi_no10_age_survived.png)
2. **Preprocessing & Normalisasi Data** ([`Tugas_02_Preprocessing_Normalisasi_Data/`](Tugas_02_Preprocessing_Normalisasi_Data/))
   - *Ekstraksi fitur, penanganan missing value `Age`, normalisasi Min-Max, Z-Score, dan Sigmoida*
3. **Klasifikasi k-NN** ([`Tugas_03_Klasifikasi_KNN/`](Tugas_03_Klasifikasi_KNN/))
   - *Normalisasi Min-Max train/test, klasifikasi k-Nearest Neighbors, evaluasi precision & error ratio*
4. **Validasi Model k-NN** ([`Tugas_04_Validasi_KNN/`](Tugas_04_Validasi_KNN/))
   - *Evaluasi k-NN menggunakan Hold-out, K-Fold Cross Validation, dan Leave-One-Out (LOO)*
5. **Decision Tree Classifier** ([`Tugas_05_Decision_Tree/`](Tugas_05_Decision_Tree/))
   - *Klasifikasi dataset Titanic menggunakan Decision Tree serta visualisasi pohon keputusan*
   - Output visualisasi: [`decision_tree.png`](Tugas_05_Decision_Tree/jawaban/decision_tree.png)
6. **Komparasi k-NN & Decision Tree (Heart Disease)** ([`Tugas_06_Komparasi_KNN_Decision_Tree_Heart/`](Tugas_06_Komparasi_KNN_Decision_Tree_Heart/))
   - *Encoding, normalisasi, komparasi k-NN (k=1, 5, 9) vs Decision Tree dengan berbagai skema validasi*
7. **UTS: Imputasi & Klasifikasi k-NN Titanic** ([`UTS_Imputasi_Klasifikasi_KNN_Titanic/`](UTS_Imputasi_Klasifikasi_KNN_Titanic/))
   - *Imputasi missing value `Age` berbasis k-NN dan klasifikasi `Survived` beserta perhitungan error ratio*
8. **Hierarchical Clustering (Average Linkage)** ([`Tugas_09_Hierarchical_Clustering_Average_Linkage/`](Tugas_09_Hierarchical_Clustering_Average_Linkage/))
   - *Clustering transaksi per negara menggunakan Agglomerative Average Linkage (`k=3`), centroid & kategorisasi*
   - Output visualisasi: [`hasil_clustering_m9.png`](Tugas_09_Hierarchical_Clustering_Average_Linkage/jawaban/hasil_clustering_m9.png)
9. **K-Means Clustering** ([`Tugas_10_Clustering_KMeans/`](Tugas_10_Clustering_KMeans/))
   - *Clustering rata-rata Qty per transaksi tiap negara dengan K-Means (10 iterasi, SSE terkecil)*
   - Output visualisasi: [`hasil_clustering_m10.png`](Tugas_10_Clustering_KMeans/jawaban/hasil_clustering_m10.png)
10. **Association Rule Mining (Apriori)** ([`Tugas_11_Association_Rule_Apriori/`](Tugas_11_Association_Rule_Apriori/))
    - *Market Basket Analysis pada transaksi negara Portugal menggunakan Apriori (`min_support=0.2`, `min_confidence=0.7`)*
11. **Predictive Mining (Linear Regression)** ([`Tugas_12_Predictive_Mining_Linear_Regression/`](Tugas_12_Predictive_Mining_Linear_Regression/))
    - *Analisis tren bulanan dan prediksi Total Qty negara Germany untuk Januari 2012 dengan Linear Regression*
    - Output visualisasi: [`hasil_pergerakan_total_qty.png`](Tugas_12_Predictive_Mining_Linear_Regression/jawaban/hasil_pergerakan_total_qty.png), [`hasil_prediksi_linear_reg.png`](Tugas_12_Predictive_Mining_Linear_Regression/jawaban/hasil_prediksi_linear_reg.png)
12. **Text Mining & Information Retrieval** ([`Tugas_13_Text_Mining_Information_Retrieval/`](Tugas_13_Text_Mining_Information_Retrieval/))
    - *Preprocessing (Sastrawi & NLTK), Term Frequency ($\ge 50\%$ max TF), ranking dokumen, dan evaluasi Precision & Recall*
    - Output visualisasi: [`grafik_precision_recall.png`](Tugas_13_Text_Mining_Information_Retrieval/jawaban/grafik_precision_recall.png)
13. **UAS: Clustering Average Linkage & Linear Regression** ([`UAS_Clustering_Average_Linkage_Linear_Regression/`](UAS_Clustering_Average_Linkage_Linear_Regression/))
    - *Clustering bulanan transaksi per negara dengan Average Linkage (`k=3`), ekstraksi cluster transaksi tinggi, dan prediksi Januari 2012*
    - Output visualisasi: [`hasil_pergerakan_transaksi_tinggi.png`](UAS_Clustering_Average_Linkage_Linear_Regression/jawaban/hasil_pergerakan_transaksi_tinggi.png), [`hasil_prediksi_linear_reg.png`](UAS_Clustering_Average_Linkage_Linear_Regression/jawaban/hasil_prediksi_linear_reg.png)

## Cara Menjalankan

Pastikan Python 3.10+ dan library yang dibutuhkan sudah terpasang:

```bash
pip install pandas numpy matplotlib scikit-learn mlxtend nltk Sastrawi
```

Masuk ke folder `jawaban` dari salah satu modul, lalu jalankan script yang diinginkan:

```powershell
cd UAS_Clustering_Average_Linkage_Linear_Regression/jawaban
py 01_load_dataset.py
```
