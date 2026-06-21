"""
veriseti.py — Türkçe tweet duygu veri setini indir, yükle, temizle ve böl.

Veri seti: anilguven/turkish_tweet_emotion_dataset (HuggingFace)
  - 4000 tweet, 5 duygu sınıfı (her birinden 800), başlık satırı yok.
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ayarlar as config
from onisleme import clean_text

import pandas as pd


def ensure_csv() -> str:
    """Veri seti yerelde yoksa HuggingFace'ten indirir (anahtar gerekmez)."""
    if not config.LOCAL_CSV.exists():
        from huggingface_hub import hf_hub_download
        print("[veri] Veri seti indiriliyor (HuggingFace)...")
        src = hf_hub_download(config.HF_DATASET_ID, config.HF_DATASET_FILE,
                              repo_type="dataset")
        shutil.copy(src, config.LOCAL_CSV)
        print(f"[veri] Kaydedildi: {config.LOCAL_CSV}")
    return str(config.LOCAL_CSV)


def load_dataframe() -> pd.DataFrame:
    """Veri setini DataFrame olarak yükler; metni temizler, geçersizleri atar."""
    ensure_csv()
    df = pd.read_csv(config.LOCAL_CSV, header=None, names=["text", "emotion"], dtype=str)
    df["emotion"] = df["emotion"].astype("object").str.strip()
    df = df[df["emotion"].isin(config.EMOTION_KEYS)].copy()
    df["clean"] = df["text"].astype(str).map(clean_text)
    df = df[df["clean"].str.len() > 1].reset_index(drop=True)
    return df


def class_counts(df: pd.DataFrame) -> dict:
    """Sınıf başına örnek sayısı."""
    return {k: int((df["emotion"] == k).sum()) for k in config.EMOTION_KEYS}


def split(df: pd.DataFrame):
    """Stratified (sınıf dengesini koruyan) eğitim/test bölmesi."""
    from sklearn.model_selection import train_test_split
    X = df["clean"].astype("object").tolist()
    y = df["emotion"].astype("object").tolist()
    return train_test_split(
        X, y, test_size=config.TEST_SIZE, random_state=config.RANDOM_STATE,
        stratify=y,
    )


if __name__ == "__main__":
    d = load_dataframe()
    print("Toplam örnek:", len(d))
    print("Sınıf dağılımı:", class_counts(d))
