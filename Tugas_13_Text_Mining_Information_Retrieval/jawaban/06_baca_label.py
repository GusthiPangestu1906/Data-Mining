from text_processor import load_labels

label = load_labels()

print("Data label.csv:")
print(label.head(15).to_string(index=False))
print(f"\nTotal baris label: {len(label)}")
print("\nDistribusi kategori pada label.csv:")
print(label["kategori"].value_counts())
