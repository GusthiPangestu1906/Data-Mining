from data_loader import load_dataset
import pandas as pd

dataset = load_dataset()
dataset["InvoiceDate"] = pd.to_datetime(dataset["InvoiceDate"])
dataset["month"] = dataset["InvoiceDate"].dt.month
dataset["year"] = dataset["InvoiceDate"].dt.year

data = dataset[dataset["year"] == 2011][
    ["InvoiceNo", "Country", "month", "year"]
].copy()

print("Data transaksi tahun 2011 (fitur InvoiceNo, Country, month, year):")
print(data.head(10))
print("\nDimensi data:", data.shape)
