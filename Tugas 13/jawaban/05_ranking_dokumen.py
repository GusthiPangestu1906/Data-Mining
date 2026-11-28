import pandas as pd
from nltk.probability import FreqDist
from text_processor import preprocess_and_tokenize, read_doc

scores = {}
for i in range(1, 51):
    doc_name = f"data{i}.txt"
    tf = FreqDist(preprocess_and_tokenize(read_doc(i)))
    max_tf = tf.most_common(1)[0][1] if len(tf) > 0 else 0
    scores[doc_name] = {w: f for w, f in tf.items() if f >= 0.5 * max_tf}

query_text = "pertumbuhan ekonomi, perkembangan pasar dan pergerakan harga saham"
querylist = preprocess_and_tokenize(query_text)

hasil_pencarian = []
for doc_name, doc_scores in scores.items():
    total_score = sum(doc_scores.get(q_word, 0) for q_word in querylist)
    hasil_pencarian.append({"Dokumen": doc_name, "Total_Score": total_score})

df_rank = pd.DataFrame(hasil_pencarian)
df_rank = df_rank.sort_values(
    by=["Total_Score", "Dokumen"], ascending=[False, True]
).reset_index(drop=True)

rankdocs = df_rank.head(10).copy()
rankdocs.insert(0, "Rank", range(1, 11))

print("Top 10 Rankdocs dengan Total Score Tertinggi:")
print(rankdocs.to_string(index=False))
