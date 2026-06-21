"""
egitim.py — TF-IDF + 3 sınıflandırıcı (Naive Bayes, Lojistik Regresyon, Linear SVM)
eğitimi, karşılaştırması ve en iyi modelin kaydedilmesi.

Çıktılar (ciktilar/):
  - sinif_dagilimi.png, model_karsilastirma.png, karisiklik_matrisi.png, karisiklik_*.png
  - metrikler.json, siniflandirma_raporu_<model>.txt
  - model/duygu_modeli.joblib  (en iyi model)
"""
import json
import os
import sys

import numpy as np
import joblib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ayarlar as config
import veriseti as data_mod
import gorseller as viz

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.calibration import CalibratedClassifierCV
from sklearn.pipeline import Pipeline
from sklearn.metrics import (accuracy_score, f1_score, confusion_matrix,
                             classification_report)


def _tfidf():
    return TfidfVectorizer(**config.TFIDF_PARAMS)


def build_models() -> dict:
    """3 farklı sınıflandırıcı; hepsi TF-IDF ile aynı vektörleştirmeyi kullanır.
    (Linear SVM, olasılık üretebilmek için kalibrasyonla sarılır.)"""
    return {
        "Naive Bayes": Pipeline([("tfidf", _tfidf()), ("clf", MultinomialNB())]),
        "Lojistik Regresyon": Pipeline([
            ("tfidf", _tfidf()),
            ("clf", LogisticRegression(max_iter=1000, C=5.0)),
        ]),
        "Linear SVM": Pipeline([
            ("tfidf", _tfidf()),
            ("clf", CalibratedClassifierCV(LinearSVC(C=1.0))),
        ]),
    }


def main():
    print("[egitim] Veri yükleniyor...")
    df = data_mod.load_dataframe()
    counts = data_mod.class_counts(df)
    print("  toplam:", len(df), "| sınıf dağılımı:", counts)
    viz.class_distribution_plot(counts, config.CIKTI_DIR / "sinif_dagilimi.png")

    Xtr, Xte, ytr, yte = data_mod.split(df)
    print(f"  eğitim={len(Xtr)}  test={len(Xte)}")

    results = []
    best = None
    for name, pipe in build_models().items():
        print(f"\n[egitim] {name} eğitiliyor...")
        pipe.fit(Xtr, ytr)
        pred = pipe.predict(Xte)
        acc = accuracy_score(yte, pred)
        mf1 = f1_score(yte, pred, average="macro")
        cm = confusion_matrix(yte, pred, labels=config.EMOTION_KEYS)
        report = classification_report(
            yte, pred, labels=config.EMOTION_KEYS,
            target_names=[config.EMOTION_TR[k] for k in config.EMOTION_KEYS],
            digits=3)
        slug = name.lower().replace(" ", "_")
        viz.confusion_matrix_plot(cm, config.EMOTION_KEYS,
                                  config.CIKTI_DIR / f"karisiklik_{slug}.png",
                                  f"Karışıklık Matrisi — {name}")
        print(f"  doğruluk={acc:.3f}  makro-F1={mf1:.3f}")
        rec = {"name": name, "accuracy": round(float(acc), 4),
               "macro_f1": round(float(mf1), 4), "report": report,
               "pipe": pipe, "slug": slug, "cm": cm.tolist()}
        results.append(rec)
        if best is None or rec["macro_f1"] > best["macro_f1"]:
            best = rec

    viz.model_comparison_plot(results, config.CIKTI_DIR / "model_karsilastirma.png")

    joblib.dump(best["pipe"], config.MODEL_PATH)
    viz.confusion_matrix_plot(np.array(best["cm"]), config.EMOTION_KEYS,
                              config.CIKTI_DIR / "karisiklik_matrisi.png",
                              f"Karışıklık Matrisi — {best['name']} (en iyi)")
    (config.CIKTI_DIR / f"siniflandirma_raporu_{best['slug']}.txt").write_text(
        best["report"], encoding="utf-8")

    metrics = {
        "dataset": config.HF_DATASET_ID,
        "n_total": len(df), "n_train": len(Xtr), "n_test": len(Xte),
        "class_counts": counts,
        "tfidf_params": {k: (list(v) if isinstance(v, tuple) else v)
                         for k, v in config.TFIDF_PARAMS.items()},
        "models": [{"name": r["name"], "accuracy": r["accuracy"],
                    "macro_f1": r["macro_f1"]} for r in results],
        "best_model": best["name"],
        "best_accuracy": best["accuracy"],
        "best_macro_f1": best["macro_f1"],
    }
    (config.CIKTI_DIR / "metrikler.json").write_text(
        json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"\n[egitim] EN İYİ MODEL: {best['name']}  (makro-F1={best['macro_f1']:.3f})")
    print(f"[egitim] Model kaydedildi -> {config.MODEL_PATH}")
    print("\n[egitim] En iyi modelin sınıflandırma raporu:\n")
    print(best["report"])
    print("[egitim] Tüm grafikler ve metrikler.json ->", config.CIKTI_DIR)


if __name__ == "__main__":
    main()
