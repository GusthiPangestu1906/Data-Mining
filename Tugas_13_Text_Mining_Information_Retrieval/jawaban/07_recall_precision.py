import pandas as pd
from nltk.probability import FreqDist
from text_processor import load_labels, preprocess_and_tokenize, read_doc

scores = {}
for i in range(1, 51):
    doc_name = f"data{i}.txt"
    tf = FreqDist(preprocess_and_tokenize(read_doc(i)))
    max_tf = tf.most_common(1)[0][1] if len(tf) > 0 else 0
    scores[doc_name] = {w: f for w, f in tf.items() if f >= 0.5 * max_tf}

query_text = "pertumbuhan ekonomi, perkembangan pasar dan pergerakan harga saham"
query_kategori = "ekonomi"
querylist = preprocess_and_tokenize(query_text)

hasil = [
    {
        "Dokumen": d,
        "Total_Score": sum(s.get(q, 0) for q in querylist),
    }
    for d, s in scores.items()
]
rankdocs = (
    pd.DataFrame(hasil)
    .sort_values(by=["Total_Score", "Dokumen"], ascending=[False, True])
    .head(10)
    .reset_index(drop=True)
)

label = load_labels()
rank_eval = pd.merge(
    rankdocs, label, left_on="Dokumen", right_on="file", how="left"
)

total_relevan_dataset = (label["kategori"] == query_kategori).sum()
relevan_kumulatif = 0
records = []

for idx, row in rank_eval.iterrows():
    rank = idx + 1
    is_relevan = row["kategori"] == query_kategori
    if is_relevan:
        relevan_kumulatif += 1

    precision = relevan_kumulatif / rank
    recall = relevan_kumulatif / total_relevan_dataset

    records.append({
        "Rank": rank,
        "Dokumen": row["Dokumen"],
        "Score": row["Total_Score"],
        "Kategori": row["kategori"],
        "Relevan": "Ya" if is_relevan else "Tidak",
        "Precision": round(precision, 4),
        "Recall": round(recall, 4),
    })

df_metrics = pd.DataFrame(records)
print("Evaluasi Precision dan Recall (Rank 1 - 10):")
print(df_metrics.to_string(index=False))
