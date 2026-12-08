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

    print(f"\n=== Bulan {i} ===")
    print(transaksi.groupby("Cluster")["Country"].count().rename("Jumlah_Negara"))
