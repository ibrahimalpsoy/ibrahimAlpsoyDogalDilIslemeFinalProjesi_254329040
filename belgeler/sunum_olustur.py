"""
sunum_olustur.py — Final sunumunu (sunum.pptx) gerçek sonuçlarla üretir.
Çalıştırma:  python belgeler/sunum_olustur.py
"""
import json
import os
import sys

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "kod"))
import ayarlar as config
import tahmin as predict

CIKTI = config.CIKTI_DIR
M = json.loads((CIKTI / "metrikler.json").read_text(encoding="utf-8"))

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
ACCENT = RGBColor(0x2B, 0x57, 0x9A)


def title_slide(title, subtitle):
    s = prs.slides.add_slide(prs.slide_layouts[0])
    s.shapes.title.text = title
    s.placeholders[1].text = subtitle
    return s


def bullet_slide(title, bullets):
    s = prs.slides.add_slide(prs.slide_layouts[1])
    s.shapes.title.text = title
    tf = s.placeholders[1].text_frame
    tf.clear()
    for i, (txt, lvl) in enumerate(bullets):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.text = txt
        para.level = lvl
        para.font.size = Pt(22 if lvl == 0 else 18)
    return s


def image_slide(title, image, comment=None):
    s = prs.slides.add_slide(prs.slide_layouts[5])
    s.shapes.title.text = title
    pic = s.shapes.add_picture(str(CIKTI / image), 0, Inches(1.5), height=Inches(5.0))
    pic.left = int((prs.slide_width - pic.width) / 2)
    if comment:
        box = s.shapes.add_textbox(Inches(0.6), Inches(6.7), Inches(12), Inches(0.6))
        para = box.text_frame.paragraphs[0]
        para.text = comment
        para.font.size = Pt(15)
        para.font.italic = True
        para.alignment = PP_ALIGN.CENTER
    return s


# 1
title_slide("Türkçe Metinlerde Makine Öğrenmesi ile Duygu Analizi",
            "Doğal Dil İşleme — Final Projesi\nİbrahim ALPSOY · 254329040\n"
            "Üsküdar Üniversitesi / Yapay Zekâ Mühendisliği Y.L. · 2026")

# 2
bullet_slide("Problem ve Amaç", [
    ("Duygu analizi: bir metnin taşıdığı duyguyu otomatik belirleme (NLP görevi)", 0),
    ("Sosyal medya, müşteri geri bildirimi, kamuoyu analizi için kritik", 1),
    ("Amaç: Türkçe bir metni 5 temel duyguya sınıflandırmak", 0),
    ("😊 Mutlu · 😠 Kızgın · 😨 Korku · 😢 Üzgün · 😲 Şaşkın", 1),
    ("(Plutchik'in 8 duygusundan 5'i — vize literatür taramasıyla bütünlük)", 1),
    ("Tamamen açık kaynak, çevrimdışı, API/anahtar gerektirmez", 0),
])

# 3
bullet_slide("Veri Seti", [
    (f"{M['dataset']} (HuggingFace)", 0),
    (f"{M['n_total']} Türkçe tweet · 5 duygu · her sınıftan 800 (TAM DENGELİ)", 1),
    ("Dengeli veri → modelin tek sınıfa yanlılığını önler, güvenilir değerlendirme", 1),
    ("Örnek tweet'ler:", 0),
    ("😠 'allahım çıldıracağım, sinirimden...'  ·  😊 'güldüm, ellerine sağlık'", 1),
    ("😨 'büyük harflerden ürktüm'  ·  😢 'nöbete gitti, hüzünlüyüm'", 1),
])
image_slide("Veri Seti — Sınıf Dağılımı", "sinif_dagilimi.png",
            "Her duygudan eşit sayıda örnek (800).")

# 4
bullet_slide("Yöntem — İşlem Hattı", [
    ("1) Metin ön işleme", 0),
    ("Türkçe küçük harf · URL/@/# temizliği · sayı & noktalama temizliği", 1),
    ("2) Öznitelik çıkarımı: TF-IDF", 0),
    (f"Tek kelime + ikili öbek (n-gram {tuple(M['tfidf_params']['ngram_range'])}), alt-doğrusal tf", 1),
    ("3) Sınıflandırma — 3 model karşılaştırması", 0),
    ("Naive Bayes · Lojistik Regresyon · Linear SVM", 1),
    ("Değerlendirme: %80 eğitim / %20 test (stratified), doğruluk + makro-F1", 0),
])

# 5
rows = [("Model", "Doğruluk", "Makro-F1")] + [
    (m["name"] + (" ★" if m["name"] == M["best_model"] else ""),
     f"{m['accuracy']:.3f}", f"{m['macro_f1']:.3f}") for m in M["models"]]
s = prs.slides.add_slide(prs.slide_layouts[5])
s.shapes.title.text = "Sonuçlar — Model Karşılaştırması"
tbl = s.shapes.add_table(len(rows), 3, Inches(2.5), Inches(1.7),
                         Inches(8.3), Inches(0.5 * len(rows))).table
for j in range(3):
    tbl.columns[j].width = Inches([4.3, 2.0, 2.0][j])
for i, row in enumerate(rows):
    for j, val in enumerate(row):
        cell = tbl.cell(i, j)
        cell.text = val
        para = cell.text_frame.paragraphs[0]
        para.font.size = Pt(18)
        para.font.bold = (i == 0)
box = s.shapes.add_textbox(Inches(1), Inches(5.6), Inches(11.3), Inches(1))
bp = box.text_frame.paragraphs[0]
bp.text = (f"En iyi model: {M['best_model']} → %{M['best_accuracy']*100:.1f} doğruluk, "
           f"{M['best_macro_f1']:.3f} makro-F1. Üç model de %96 üzeri.")
bp.font.size = Pt(18); bp.font.bold = True; bp.font.color.rgb = ACCENT

image_slide("Model Karşılaştırması", "model_karsilastirma.png",
            "Üç sınıflandırıcı da yüksek ve birbirine yakın başarım gösterir.")

# 6
image_slide("En İyi Modelin Karışıklık Matrisi", "karisiklik_matrisi.png",
            "'Şaşkın' neredeyse kusursuz; en çok 'mutlu'↔'üzgün' karışması.")

# 7
ex = [
    "Bugün sınavı geçtiğimi öğrendim, çok mutluyum!",
    "Bu kadar kötü hizmeti hak etmiyorum, çok sinirliyim!",
    "Gece evde garip sesler duyunca çok korktum.",
    "İnanamıyorum, hiç beklemediğim bir sürpriz!",
]
bl = []
for t in ex:
    r = predict.predict(t)
    top = max(r["proba"], key=r["proba"].get) if r["proba"] else r["emotion"]
    conf = r["proba"].get(top, 0)
    bl.append((f"“{t}”", 0))
    bl.append((f"→ {r['emoji']} {r['tr']}  (%{conf*100:.0f})", 1))
bullet_slide("Örnek Tahminler (canlı model çıktısı)", bl)

# 8
bullet_slide("Web Demo (Streamlit)", [
    ("Kullanıcı bir Türkçe cümle yazar → anlık duygu tahmini", 0),
    ("Çıktı: duygu + emoji + her sınıf için olasılık çubukları", 1),
    ("Model/veri seti bilgisi ve grafikler arayüzde gösterilir", 1),
    ("Çalıştırma:  ./calistir.sh", 0),
])

# 9
bullet_slide("Tartışma ve Sınırlılıklar", [
    ("Güçlü yanlar: hafif, hızlı, yorumlanabilir, anahtarsız/çevrimdışı", 0),
    ("TF-IDF + geleneksel ML, Türkçe'de güçlü temel (Görmez vd., 2024 ile uyumlu)", 1),
    ("Sınırlılıklar:", 0),
    ("Tweet alanına özgü; ironi ve örtük duyguda zayıf (Tokcaer, 2021)", 1),
    ("TF-IDF bağlamı sınırlı yakalar", 1),
    ("Gelecek çalışma: BERTurk/DistilBERT karşılaştırması (Yıldız vd., 2025)", 0),
])

# 10
bullet_slide("Sonuç", [
    (f"Türkçe metinde 5 duygu sınıflandırması: %{M['best_accuracy']*100:.1f} doğruluk", 0),
    ("Vize literatür taramasındaki yöntemlerin gerçek veri üzerinde uygulaması", 0),
    ("Uçtan uca, açık kaynak, tekrarlanabilir sistem + web demo", 0),
    ("Teşekkürler!", 0),
])

out = os.path.join(ROOT, "sunum.pptx")
prs.save(out)
print("Sunum oluşturuldu:", out, "| slayt sayısı:", len(prs.slides._sldIdLst))
