from text_processor import preprocess_and_tokenize

query_text = "pertumbuhan ekonomi, perkembangan pasar dan pergerakan harga saham"
query_kategori = "ekonomi"

querylist = preprocess_and_tokenize(query_text)

print("Query Awal     :", query_text)
print("Kategori Query :", query_kategori)
print("Hasil querylist:", querylist)
