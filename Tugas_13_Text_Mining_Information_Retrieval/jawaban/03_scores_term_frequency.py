from nltk.probability import FreqDist
from text_processor import preprocess_and_tokenize, read_doc

scores = {}

for i in range(1, 51):
    doc_name = f"data{i}.txt"
    tokens = preprocess_and_tokenize(read_doc(i))
    tf = FreqDist(tokens)

    if len(tf) > 0:
        max_tf = tf.most_common(1)[0][1]
        threshold = 0.5 * max_tf
        filtered_tf = {word: freq for word, freq in tf.items() if freq >= threshold}
    else:
        filtered_tf = {}

    scores[doc_name] = filtered_tf

print("Hasil Scores TF (>= 50% max TF) per Dokumen:")
for doc_name, kw_scores in scores.items():
    sorted_kw = dict(sorted(kw_scores.items(), key=lambda x: x[1], reverse=True))
    print(f"{doc_name:10s} : {sorted_kw}")
