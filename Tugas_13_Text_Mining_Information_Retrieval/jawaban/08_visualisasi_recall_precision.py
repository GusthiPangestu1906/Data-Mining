import os
import matplotlib.pyplot as plt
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
total_relevan = (label["kategori"] == query_kategori).sum()

ranks, precisions, recalls = [], [], []
rel_count = 0

for idx, row in rank_eval.iterrows():
    r = idx + 1
    if row["kategori"] == query_kategori:
        rel_count += 1
    ranks.append(r)
    precisions.append(rel_count / r)
    recalls.append(rel_count / total_relevan)

plt.figure(figsize=(10, 5))
plt.plot(
    ranks,
    precisions,
    marker="o",
    linewidth=2,
    color="#1f77b4",
    label="Precision",
)
plt.plot(
    ranks, recalls, marker="s", linewidth=2, color="#ff7f0e", label="Recall"
)

for r, p, rec in zip(ranks, precisions, recalls):
    plt.annotate(
        f"{p:.2f}",
        (r, p),
        textcoords="offset points",
        xytext=(0, 8),
        ha="center",
        fontsize=8,
        color="#1f77b4",
    )
    plt.annotate(
        f"{rec:.2f}",
        (r, rec),
        textcoords="offset points",
        xytext=(0, -14),
        ha="center",
        fontsize=8,
        color="#d95f02",
    )

plt.title(
    "Grafik Precision dan Recall (Ranking 1 - 10)",
    fontsize=12,
    fontweight="bold",
)
plt.xlabel("Ranking Dokumen (1 - 10)", fontsize=10)
plt.ylabel("Nilai (0.0 - 1.0)", fontsize=10)
plt.xticks(ranks)
plt.ylim(-0.08, 1.15)
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()

output_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "grafik_precision_recall.png"
)
plt.savefig(output_path, dpi=300)
print(f"Grafik visualisasi disimpan di: {output_path}")
plt.show()
