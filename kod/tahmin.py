"""
tahmin.py — Eğitilen modelle yeni bir Türkçe metnin duygusunu tahmin eder.

Kullanım:
    python kod/tahmin.py "bugün çok mutluyum, harika bir haber aldım"
"""
import os
import sys

import joblib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ayarlar as config
from onisleme import clean_text

_model = None


def _get_model():
    global _model
    if _model is None:
        if not config.MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Model bulunamadı: {config.MODEL_PATH}\n"
                f"Önce eğitin:  python kod/egitim.py")
        _model = joblib.load(config.MODEL_PATH)
    return _model


def predict(text: str) -> dict:
    """Bir metni duygu sınıfına atar; emoji ve sınıf olasılıklarını döndürür."""
    model = _get_model()
    clean = clean_text(text)
    label = model.predict([clean])[0]
    proba = {}
    if hasattr(model, "predict_proba"):
        probs = model.predict_proba([clean])[0]
        classes = list(model.classes_)
        proba = {c: round(float(probs[classes.index(c)]), 4)
                 for c in config.EMOTION_KEYS if c in classes}
    return {
        "emotion": label,
        "tr": config.EMOTION_TR.get(label, label),
        "emoji": config.EMOTION_EMOJI.get(label, ""),
        "proba": proba,
        "clean": clean,
    }


if __name__ == "__main__":
    txt = " ".join(sys.argv[1:]) or "bu haber beni çok mutlu etti, harika bir gün"
    r = predict(txt)
    print(f"\n{r['emoji']}  {r['tr']}   <-  {txt!r}\n")
    for k, v in sorted(r["proba"].items(), key=lambda x: -x[1]):
        bar = "█" * int(v * 30)
        print(f"  {config.EMOTION_EMOJI[k]} {config.EMOTION_TR[k]:7s} {v:5.2f} {bar}")
