from data_loader import load_dataset
import os
import matplotlib.pyplot as plt
import pandas as pd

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

x = TotalQty["month"].values
y = TotalQty["TotalQty_Value"].values

plt.figure(figsize=(10, 5))
plt.scatter(x, y, color="#1f77b4", s=50, label="Total Qty Bulanan")
plt.plot(x, y, color="#1f77b4", linewidth=2, linestyle="-")

plt.title("Pergerakan Nilai Total Qty Germany (Tahun 2011)", fontsize=12, fontweight="bold")
plt.xlabel("month", fontsize=10)
plt.ylabel("total Qty", fontsize=10)
plt.xticks(list(range(1, 13)))
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()

script_dir = os.path.dirname(os.path.abspath(__file__))
output_path = os.path.join(script_dir, "hasil_pergerakan_total_qty.png")
plt.savefig(output_path, dpi=300)
print(f"Grafik pergerakan TotalQty disimpan di: {output_path}")

plt.show()
