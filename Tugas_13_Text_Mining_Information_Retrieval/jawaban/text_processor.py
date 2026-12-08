import hashlib
import json
import os
import re
import string
import nltk
import pandas as pd
from nltk.tokenize import word_tokenize
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory

workspace_nltk_data = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "nltk_data")
)
if os.path.exists(workspace_nltk_data) and workspace_nltk_data not in nltk.data.path:
    nltk.data.path.insert(0, workspace_nltk_data)

try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    nltk.download("punkt", quiet=True)
    nltk.download("punkt_tab", quiet=True)

_stopword_remover = StopWordRemoverFactory().create_stop_word_remover()
_stemmer = StemmerFactory().create_stemmer()
_cache_dict = None


def get_dataset_dir():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(script_dir, "..", "data"),
        os.path.join(script_dir, "..", "News Dataset"),
        os.path.join(script_dir, "data"),
        os.path.join(script_dir, "News Dataset"),
        script_dir,
        os.path.join(os.getcwd(), "Tugas_13_Text_Mining_Information_Retrieval", "data"),
        os.path.join(os.getcwd(), "data"),
        os.getcwd(),
    ]
    for folder in candidates:
        if os.path.exists(os.path.join(folder, "data1.txt")):
            return os.path.abspath(folder)
    raise FileNotFoundError("Folder dataset (data1.txt - data50.txt) tidak ditemukan.")


def _get_cache():
    global _cache_dict
    if _cache_dict is None:
        cache_path = os.path.join(get_dataset_dir(), ".tokens_cache.json")
        if os.path.exists(cache_path):
            try:
                with open(cache_path, "r", encoding="utf-8") as f:
                    _cache_dict = json.load(f)
            except Exception:
                _cache_dict = {}
        else:
            _cache_dict = {}
    return _cache_dict


def _save_cache():
    global _cache_dict
    if _cache_dict is not None:
        cache_path = os.path.join(get_dataset_dir(), ".tokens_cache.json")
        try:
            with open(cache_path, "w", encoding="utf-8") as f:
                json.dump(_cache_dict, f)
        except Exception:
            pass


def read_doc(i):
    folder = get_dataset_dir()
    filepath = os.path.join(folder, f"data{i}.txt")
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def load_labels():
    folder = get_dataset_dir()
    csv_path = os.path.join(folder, "label.csv")

    df_check = pd.read_csv(csv_path, nrows=1, header=None)
    first_val = str(df_check.iloc[0, 0]).strip().lower()

    if first_val.startswith("data"):
        df = pd.read_csv(csv_path, header=None, names=["file", "kategori"])
    else:
        df = pd.read_csv(csv_path)
        df.columns = ["file", "kategori"]

    df["file"] = df["file"].astype(str).str.strip()
    df["file"] = df["file"].apply(
        lambda x: x if x.endswith(".txt") else f"{x}.txt"
    )
    df["kategori"] = df["kategori"].astype(str).str.strip().str.lower()
    return df


def preprocess_and_tokenize(text):
    cache = _get_cache()
    key = hashlib.md5(text.encode("utf-8")).hexdigest()
    if key in cache:
        return cache[key]

    text_clean = text.lower()
    text_clean = re.sub(r"\d+", "", text_clean)
    text_clean = text_clean.translate(str.maketrans("", "", string.punctuation))
    text_clean = text_clean.strip()

    text_clean = _stopword_remover.remove(text_clean)
    text_clean = _stemmer.stem(text_clean)

    tokens = word_tokenize(text_clean)
    cache[key] = tokens
    _save_cache()
    return tokens
