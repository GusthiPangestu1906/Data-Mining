from data_loader import load_dataset
import os
import matplotlib.pyplot as plt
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
    transaksi_tinggi[i] = float(sorted_centroid.iloc[-1])

x = list(range(1, 13))
y = [transaksi_tinggi[i] for i in x]

plt.figure(figsize=(10, 5))
plt.scatter(x, y, color="#1f77b4", s=50, label="Transaksi Tinggi Bulanan")
plt.plot(x, y, color="#1f77b4", linewidth=2, linestyle="-")

for mx, my in zip(x, y):
    plt.annotate(
        f"{my:.1f}",
        (mx, my),
        textcoords="offset points",
        xytext=(0, 8),
        ha="center",
        fontsize=8,
    )

plt.title(
    "Pergerakan Nilai Transaksi Tinggi per Bulan (Tahun 2011)",
    fontsize=12,
    fontweight="bold",
)
plt.xlabel("month (1-12)", fontsize=10)
plt.ylabel("transaksi_tinggi", fontsize=10)
plt.xticks(x)
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()

script_dir = os.path.dirname(os.path.abspath(__file__))
output_path = os.path.join(script_dir, "hasil_pergerakan_transaksi_tinggi.png")
plt.savefig(output_path, dpi=300)
print(f"Grafik pergerakan transaksi_tinggi disimpan di: {output_path}")

plt.show()
