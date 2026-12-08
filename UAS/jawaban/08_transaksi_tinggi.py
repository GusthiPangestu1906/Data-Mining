from data_loader import load_dataset
import pandas as pd
from sklearn.cluster import AgglomerativeClustering

dataset = load_dataset()
dataset["InvoiceDate"] = pd.to_datetime(dataset["InvoiceDate"])
dataset["month"] = dataset["InvoiceDate"].dt.month
dataset["year"] = dataset["InvoiceDate"].dt.year

data = dataset[dataset["year"] == 2011][
    ["InvoiceNo", "Country", "month", "year"]
].copy()

transaksi_tinggi = {}

for i in range(1, 13):
    data_bulan = data[data["month"] == i].copy()
    transaksi = (
        data_bulan.groupby("Country")["InvoiceNo"]
        .nunique()
        .reset_index(name="Jumlah_Transaksi")
    )

    cluster = AgglomerativeClustering(n_clusters=3, linkage="average")
    transaksi["Cluster"] = cluster.fit_predict(transaksi[["Jumlah_Transaksi"]].values)

    centroid = transaksi.groupby("Cluster")["Jumlah_Transaksi"].mean()
    sorted_centroid = centroid.sort_values(ascending=True)

    high_cluster_id = sorted_centroid.index[-1]
    transaksi_tinggi[i] = float(sorted_centroid.iloc[-1])
    negara_tinggi = transaksi[transaksi["Cluster"] == high_cluster_id]["Country"].tolist()

    print(f"Bulan {i:2d} | Nilai transaksi_tinggi[{i:2d}] = {transaksi_tinggi[i]:8.2f} | Negara: {negara_tinggi}")
