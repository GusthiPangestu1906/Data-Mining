from data_loader import load_dataset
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

print("Total Qty per bulan (Germany 2011):")
print(TotalQty.to_string(index=False))
