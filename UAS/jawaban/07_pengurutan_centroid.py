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

    print(f"\nBulan {i} - Centroid Terurut (Ascending):")
    for rank, (c_id, val) in enumerate(sorted_centroid.items()):
        print(f"  Urutan {rank} -> Cluster {c_id}: {val:.2f}")
