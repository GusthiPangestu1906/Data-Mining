from data_loader import load_dataset
import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

dataset = load_dataset()
dataset["InvoiceDate"] = pd.to_datetime(dataset["InvoiceDate"])
dataset["month"] = dataset["InvoiceDate"].dt.month
dataset["year"] = dataset["InvoiceDate"].dt.year

data = dataset[
    (dataset["Country"] == "Germany") & (dataset["year"] == 2011)
].copy()

TotalQty = (
    data.groupby("month")["Qty"].sum().reset_index(name="TotalQty_Value")
)

x = TotalQty["month"].values.reshape(-1, 1)
y = TotalQty["TotalQty_Value"].values

linreg = LinearRegression()
linreg.fit(x, y)

next_x = np.array([[13]])
PredictedQty = linreg.predict(next_x)

pred_y = linreg.predict(x)
mse = mean_squared_error(y, pred_y)

print("=== HASIL PREDIKSI LINEAR REGRESSION ===")
print(f"Koefisien (Slope)            : {linreg.coef_[0]:.4f}")
print(f"Intersep                     : {linreg.intercept_:.4f}")
print(f"MSE Model Latih              : {mse:.4f}")
print(f"Prediksi Januari 2012 (x=13) : {PredictedQty.item():.2f} unit")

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

# Plot titik prediksi Januari 2012
plt.scatter(
    next_x,
    PredictedQty,
    color="red",
    s=80,
    zorder=5,
    label=f"Prediksi Jan 2012 ({PredictedQty.item():.1f})",
)

# Perpanjang garis regresi ke titik proyeksi
plt.plot([12, 13], [pred_y[-1], PredictedQty[0]], color="#ff7f0e", linestyle="--")

plt.title(
    "Prediksi Total Qty Germany - Januari 2012 (Linear Regression)",
    fontsize=12,
    fontweight="bold",
)
plt.xlabel("Month (1-12: 2011, 13: Jan 2012)", fontsize=10)
plt.ylabel("Total Qty", fontsize=10)
plt.xticks(list(range(1, 14)))
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()

script_dir = os.path.dirname(os.path.abspath(__file__))
output_path = os.path.join(script_dir, "hasil_prediksi_linear_reg.png")
plt.savefig(output_path, dpi=300)
print(f"Grafik regresi disimpan di: {output_path}")

plt.show()
