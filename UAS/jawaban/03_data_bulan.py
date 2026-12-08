from data_loader import load_dataset
import pandas as pd

dataset = load_dataset()
dataset["InvoiceDate"] = pd.to_datetime(dataset["InvoiceDate"])
dataset["month"] = dataset["InvoiceDate"].dt.month
dataset["year"] = dataset["InvoiceDate"].dt.year

data = dataset[dataset["year"] == 2011][
    ["InvoiceNo", "Country", "month", "year"]
].copy()

for i in range(1, 13):
    data_bulan = data[data["month"] == i].copy()
    print(f"Bulan {i:2d}: {len(data_bulan)} baris data")
