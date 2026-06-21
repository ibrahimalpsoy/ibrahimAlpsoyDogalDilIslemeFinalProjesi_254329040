"""
ayarlar.py — Proje genelinde paylaşılan sabitler.

Türkçe metinlerde 5 sınıflı duygu analizi:
  mutlu 😊 · kizgin 😠 · korku 😨 · uzgun 😢 · surpriz 😲
(Bu 5 duygu, Plutchik'in 8 temel duygusunun 5'ine karşılık gelir.)
"""
from pathlib import Path

# ---------------------------------------------------------------------------
# Yollar
# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
VERI_DIR = BASE_DIR / "veri"
MODEL_DIR = BASE_DIR / "model"
CIKTI_DIR = BASE_DIR / "ciktilar"
for _d in (VERI_DIR, MODEL_DIR, CIKTI_DIR):
    _d.mkdir(parents=True, exist_ok=True)

# Eski kodla uyum için kısa adlar (diğer modüller bunları kullanıyor)
DATA_DIR = VERI_DIR
MODELS_DIR = MODEL_DIR
RESULTS_DIR = CIKTI_DIR

# ---------------------------------------------------------------------------
# Veri seti (HuggingFace) — Türkçe tweet duygu veri seti, 4000 satır, 5 sınıf
# ---------------------------------------------------------------------------
HF_DATASET_ID = "anilguven/turkish_tweet_emotion_dataset"
HF_DATASET_FILE = "Turkish_Tweet_Dataset.csv"
LOCAL_CSV = VERI_DIR / "duygu_verisi.csv"

# ---------------------------------------------------------------------------
# 5 duygu sınıfı
# ---------------------------------------------------------------------------
EMOTIONS = [
    {"key": "mutlu",   "tr": "Mutlu",  "emoji": "😊", "color": "#F4B400"},
    {"key": "kizgin",  "tr": "Kızgın", "emoji": "😠", "color": "#E53935"},
    {"key": "korku",   "tr": "Korku",  "emoji": "😨", "color": "#6A1B9A"},
    {"key": "uzgun",   "tr": "Üzgün",  "emoji": "😢", "color": "#1E88E5"},
    {"key": "surpriz", "tr": "Şaşkın", "emoji": "😲", "color": "#00ACC1"},
]
EMOTION_KEYS  = [e["key"] for e in EMOTIONS]
EMOTION_TR    = {e["key"]: e["tr"] for e in EMOTIONS}
EMOTION_EMOJI = {e["key"]: e["emoji"] for e in EMOTIONS}
EMOTION_COLOR = {e["key"]: e["color"] for e in EMOTIONS}

# ---------------------------------------------------------------------------
# Eğitim / model ayarları
# ---------------------------------------------------------------------------
TEST_SIZE = 0.2
RANDOM_STATE = 42
TFIDF_PARAMS = {
    "ngram_range": (1, 2),
    "min_df": 2,
    "max_features": 50000,
    "sublinear_tf": True,
}
MODEL_PATH = MODEL_DIR / "duygu_modeli.joblib"
