from data_loader import load_dataset
import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import AgglomerativeClustering
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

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

x = np.arange(1, 13).reshape(-1, 1)
y = np.array([transaksi_tinggi[i] for i in range(1, 13)])

linreg = LinearRegression()
linreg.fit(x, y)

next_x = np.array([[13]])
PredictedVal = linreg.predict(next_x)

pred_y = linreg.predict(x)
mse = mean_squared_error(y, pred_y)

print("Hasil Prediksi Linear Regression:")
print(f"Koefisien (Slope)            : {linreg.coef_[0]:.4f}")
print(f"Intersep                     : {linreg.intercept_:.4f}")
print(f"MSE Model Latih              : {mse:.4f}")
print(f"Prediksi Januari 2012 (x=13) : {PredictedVal.item():.2f}")

plt.figure(figsize=(10, 5))
plt.scatter(x, y, color="#1f77b4", label="Data Aktual (2011)")
plt.plot(x, y, color="#1f77b4", alpha=0.5, linestyle=":")
plt.plot(
    x,
    pred_y,
    color="#ff7f0e",
    linewidth=2,
    label="Garis Regresi (Tren Linier)",
)

plt.scatter(
    next_x,
    PredictedVal,
    color="red",
    s=80,
    zorder=5,
    label=f"Prediksi Jan 2012 ({PredictedVal.item():.1f})",
)

plt.plot([12, 13], [pred_y[-1], PredictedVal[0]], color="#ff7f0e", linestyle="--")

plt.title(
    "Prediksi Nilai Transaksi Tinggi - Januari 2012 (Linear Regression)",
    fontsize=12,
    fontweight="bold",
)
plt.xlabel("Month (1-12: 2011, 13: Jan 2012)", fontsize=10)
plt.ylabel("transaksi_tinggi", fontsize=10)
plt.xticks(list(range(1, 14)))
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()

script_dir = os.path.dirname(os.path.abspath(__file__))
output_path = os.path.join(script_dir, "hasil_prediksi_linear_reg.png")
plt.savefig(output_path, dpi=300)
print(f"Grafik regresi disimpan di: {output_path}")

plt.show()
