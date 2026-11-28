from text_processor import preprocess_and_tokenize, read_doc

keywords_dict = {}
for i in range(1, 51):
    raw_text = read_doc(i)
    keywords_dict[f"data{i}.txt"] = preprocess_and_tokenize(raw_text)

print("Proses Tokenizing, Filtering, dan Stemming selesai untuk 50 dokumen.")
print("\nContoh Keywords pada data1.txt (15 token pertama):")
print(keywords_dict["data1.txt"][:15])
print(f"Total token bersih data1.txt: {len(keywords_dict['data1.txt'])}")
