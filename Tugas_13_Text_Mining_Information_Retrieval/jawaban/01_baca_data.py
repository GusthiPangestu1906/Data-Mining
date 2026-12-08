from text_processor import read_doc

data_docs = {}
for i in range(1, 51):
    data_docs[f"data{i}.txt"] = read_doc(i)

print(f"Berhasil membaca {len(data_docs)} dokumen berita.")
print("\nContoh Isi data1.txt (250 karakter pertama):")
print(data_docs["data1.txt"][:250] + "...")
