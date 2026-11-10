from data_loader import load_dataset
import pandas as pd

dataset = load_dataset()
dataset["InvoiceDate"] = pd.to_datetime(dataset["InvoiceDate"])
dataset["month"] = dataset["InvoiceDate"].dt.month
dataset["year"] = dataset["InvoiceDate"].dt.year

data = dataset[
    (dataset["Country"] == "Germany") & (dataset["year"] == 2011)
][["Country", "year", "month", "Qty"]].copy()

print("Data transaksi Germany tahun 2011:")
print(data.head())
print("\nDimensi data:", data.shape)
print("Daftar bulan:", sorted(data["month"].unique().tolist()))
