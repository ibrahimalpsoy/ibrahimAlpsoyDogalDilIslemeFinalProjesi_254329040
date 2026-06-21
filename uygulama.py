"""
uygulama.py — Streamlit demo: Türkçe Metinde Duygu Analizi.

Çalıştırma:
    streamlit run uygulama.py
"""
import json
import os
import sys

import streamlit as st

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "kod"))
import ayarlar as config

st.set_page_config(page_title="Türkçe Duygu Analizi", page_icon="🎭", layout="centered")


@st.cache_resource
def load_predictor():
    import tahmin as pr
    pr._get_model()
    return pr


st.title("🎭 Türkçe Metinde Duygu Analizi")
st.caption("TF-IDF + Makine Öğrenmesi · 5 duygu: "
           "😊 Mutlu · 😠 Kızgın · 😨 Korku · 😢 Üzgün · 😲 Şaşkın")

if not config.MODEL_PATH.exists():
    st.error("Model bulunamadı. Terminalde önce eğitin:  `python kod/egitim.py`")
    st.stop()

pr = load_predictor()

txt = st.text_area("Bir Türkçe cümle yazın:",
                   "Bugün sınavı geçtiğimi öğrendim, çok mutluyum!", height=100)

if st.button("Duyguyu Analiz Et", type="primary") and txt.strip():
    r = pr.predict(txt)
    st.markdown(f"<h1 style='text-align:center'>{r['emoji']} {r['tr']}</h1>",
                unsafe_allow_html=True)
    if r["proba"]:
        st.bar_chart({config.EMOTION_TR[k]: r["proba"].get(k, 0)
                      for k in config.EMOTION_KEYS})
        top = max(r["proba"], key=r["proba"].get)
        st.caption(f"En yüksek olasılık: {config.EMOTION_TR[top]} "
                   f"(%{r['proba'][top]*100:.0f})")

with st.expander("📊 Model ve veri seti bilgisi"):
    mpath = config.CIKTI_DIR / "metrikler.json"
    if mpath.exists():
        m = json.loads(mpath.read_text(encoding="utf-8"))
        st.write(f"**Veri seti:** `{m['dataset']}` · {m['n_total']} tweet · "
                 f"{len(config.EMOTION_KEYS)} duygu sınıfı")
        st.write(f"**En iyi model:** {m['best_model']} · "
                 f"Doğruluk {m['best_accuracy']:.2f} · Makro-F1 {m['best_macro_f1']:.2f}")
        st.table(m["models"])
    for img, cap in [("model_karsilastirma.png", "Model karşılaştırması"),
                     ("karisiklik_matrisi.png", "Karışıklık matrisi (en iyi model)"),
                     ("sinif_dagilimi.png", "Sınıf dağılımı")]:
        p = config.CIKTI_DIR / img
        if p.exists():
            st.image(str(p), caption=cap, use_container_width=True)

st.divider()
st.caption("Doğal Dil İşleme — Final Projesi · Veri: HuggingFace "
           "anilguven/turkish_tweet_emotion_dataset")
