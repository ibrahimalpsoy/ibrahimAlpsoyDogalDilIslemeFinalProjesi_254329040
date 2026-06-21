"""
rapor_olustur.py — Final raporunu (rapor.docx) gerçek sonuçlarla üretir.

Çalıştırma:  python belgeler/rapor_olustur.py
"""
import json
import os
import sys

from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "kod"))
import ayarlar as config
import tahmin as predict

CIKTI = config.CIKTI_DIR
metrics = json.loads((CIKTI / "metrikler.json").read_text(encoding="utf-8"))
report_txt = (CIKTI / f"siniflandirma_raporu_{metrics['best_model'].lower().replace(' ', '_')}.txt").read_text(encoding="utf-8")

doc = Document()
doc.core_properties.author = "İbrahim ALPSOY"
doc.core_properties.last_modified_by = "İbrahim ALPSOY"
doc.core_properties.title = "Türkçe Metinlerde Makine Öğrenmesi ile Duygu Analizi"
doc.styles["Normal"].font.name = "Calibri"
doc.styles["Normal"].font.size = Pt(11)


def h(text, level=1):
    doc.add_heading(text, level=level)


def p(text, italic=False, bold=False, align=None, size=None):
    par = doc.add_paragraph()
    run = par.add_run(text)
    run.italic = italic
    run.bold = bold
    if size:
        run.font.size = Pt(size)
    if align == "center":
        par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return par


def mono(text):
    par = doc.add_paragraph()
    run = par.add_run(text)
    run.font.name = "Consolas"
    run.font.size = Pt(9)
    return par


def img(name, width=6.0):
    path = CIKTI / name
    if path.exists():
        doc.add_picture(str(path), width=Inches(width))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER


# Kapak
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run("Türkçe Metinlerde Makine Öğrenmesi ile Duygu Analizi")
r.bold = True
r.font.size = Pt(20)
p("Doğal Dil İşleme Dersi — Final Projesi", align="center", size=13)
p("", align="center")
p("İbrahim ALPSOY — 254329040", align="center", size=12)
p("Üsküdar Üniversitesi / Yapay Zekâ Mühendisliği Yüksek Lisans", align="center", size=12)
p("2026", align="center", size=12)
doc.add_paragraph()

# Özet
h("Özet", 1)
p("Bu çalışmada, Türkçe metinlerde beş temel duygunun (mutluluk, kızgınlık, korku, "
  "üzüntü ve şaşkınlık) otomatik olarak sınıflandırılması amaçlanmıştır. Vize ödevi "
  "kapsamında hazırlanan duygu analizi literatür taramasında öne çıkan TF-IDF tabanlı "
  "öznitelik çıkarımı ve geleneksel makine öğrenmesi yöntemleri, gerçek bir Türkçe tweet "
  f"veri seti ({metrics['n_total']} örnek, beş sınıf dengeli) üzerinde uygulanmıştır. "
  "Naive Bayes, Lojistik Regresyon ve Linear SVM modelleri karşılaştırılmış; en iyi sonuç "
  f"{metrics['best_model']} modeliyle %{metrics['best_accuracy']*100:.1f} doğruluk ve "
  f"{metrics['best_macro_f1']:.3f} makro-F1 skoru ile elde edilmiştir. Sistem, kullanıcının "
  "girdiği bir Türkçe cümlenin duygusunu emoji ve olasılıklarla gösteren bir web arayüzü "
  "(Streamlit) ile demolaştırılmıştır.")
p("Anahtar Kelimeler: duygu analizi, doğal dil işleme, Türkçe, TF-IDF, makine öğrenmesi, "
  "metin sınıflandırma.", italic=True)

# 1. Giriş
h("1. Giriş", 1)
p("Sosyal medya ve çevrimiçi platformların yaygınlaşmasıyla birlikte, kullanıcıların "
  "ürettiği metinlerden duygu durumunu otomatik olarak çıkarmak; müşteri geri bildirimi "
  "analizi, sosyal medya izleme ve kamuoyu araştırmaları gibi pek çok alanda önem "
  "kazanmıştır (Liu, 2012). Duygu analizi, bir metnin taşıdığı duygu durumunu otomatik "
  "olarak belirlemeye yarayan bir doğal dil işleme (DDİ) görevidir.")
p("Vize ödevi olarak hazırladığım literatür taramasında, duygu analizinin sözlük tabanlı "
  "yöntemlerden makine öğrenmesine, oradan BERT ve büyük dil modellerine (LLM) doğru "
  "evrildiği incelenmişti. Bu final projesinde, taramada öne çıkan ve Türkçe için etkinliği "
  "raporlanan TF-IDF + geleneksel makine öğrenmesi yaklaşımı pratiğe dökülmüştür. Projenin "
  "amacı, Türkçe bir metni beş temel duygudan birine sınıflandıran, tamamen açık kaynaklı "
  "ve çevrimdışı çalışabilen bir model geliştirmek ve farklı sınıflandırıcıları "
  "karşılaştırmaktır.")

# 2. İlgili Çalışmalar
h("2. İlgili Çalışmalar", 1)
p("Türkçe duygu analizi, dilin eklemeli yapısı ve etiketli veri kısıtı nedeniyle "
  "İngilizceye kıyasla daha zorludur (Tokcaer, 2021). Görmez vd. (2024), Türkçe metinlerde "
  "TF-IDF tabanlı vektörleştirmenin klasik makine öğrenmesi yöntemleriyle güçlü sonuçlar "
  "verdiğini raporlamıştır. Yıldız vd. (2025) ise DistilBERT gibi derin öğrenme modellerinin "
  "geleneksel yöntemleri geride bıraktığını göstermiştir. Bu projede, hesaplama maliyeti "
  "düşük, yorumlanabilir ve anahtar/GPU gerektirmeyen bir temel oluşturmak amacıyla TF-IDF + "
  "geleneksel makine öğrenmesi yöntemi tercih edilmiş; derin öğrenme (BERTurk) karşılaştırması "
  "gelecek çalışma olarak bırakılmıştır.")

# 3. Veri Seti
h("3. Veri Seti", 1)
p(f"Çalışmada HuggingFace üzerinde açık erişimli `{metrics['dataset']}` veri seti "
  f"kullanılmıştır. Veri seti {metrics['n_total']} Türkçe tweet içermekte olup beş duygu "
  "sınıfına ayrılmıştır ve her sınıfta eşit sayıda (800) örnek bulunmaktadır. Sınıfların "
  "dengeli olması, modellerin tek bir sınıfa yanlılık göstermesini engeller ve değerlendirme "
  "sonuçlarını daha güvenilir kılar.")
counts = metrics["class_counts"]
table = doc.add_table(rows=1, cols=3)
table.style = "Light Grid Accent 1"
hdr = table.rows[0].cells
hdr[0].text = "Duygu"; hdr[1].text = "Etiket"; hdr[2].text = "Örnek sayısı"
for k in config.EMOTION_KEYS:
    row = table.add_row().cells
    row[0].text = f"{config.EMOTION_EMOJI[k]} {config.EMOTION_TR[k]}"
    row[1].text = k
    row[2].text = str(counts.get(k, 0))
doc.add_paragraph()
img("sinif_dagilimi.png", 5.5)
p("Şekil 1. Veri setindeki sınıfların dağılımı (dengeli).", italic=True, align="center", size=9)

# 4. Yöntem
h("4. Yöntem", 1)
p("Önerilen sistem üç aşamadan oluşur: metin ön işleme, TF-IDF ile öznitelik çıkarımı ve "
  "sınıflandırma.")
h("4.1. Metin Ön İşleme", 2)
p("Tweet metinleri gürültülü olduğundan şu adımlarla temizlenmiştir: (i) Türkçe'ye duyarlı "
  "küçük harfe çevirme (örn. 'I'→'ı', 'İ'→'i'), (ii) bağlantı (URL) ve kullanıcı/etiket "
  "(@, #) ifadelerinin kaldırılması, (iii) sayıların ve noktalama işaretlerinin temizlenmesi, "
  "(iv) fazla boşlukların sadeleştirilmesi.")
h("4.2. Öznitelik Çıkarımı: TF-IDF", 2)
tf = metrics["tfidf_params"]
p(f"Temizlenen metinler TF-IDF (Term Frequency–Inverse Document Frequency) yöntemiyle "
  f"sayısal vektörlere dönüştürülmüştür. Tek kelimelerin yanı sıra ikili kelime öbekleri de "
  f"(n-gram aralığı {tuple(tf['ngram_range'])}) öznitelik olarak kullanılmış; en az "
  f"{tf['min_df']} dokümanda geçen terimler dikkate alınmış ve alt-doğrusal terim frekansı "
  "uygulanmıştır. Bu sayede sık geçen ama ayırt edici olmayan kelimelerin etkisi azaltılır.")
h("4.3. Sınıflandırıcılar", 2)
p("Aynı TF-IDF öznitelikleri üzerinde üç farklı sınıflandırıcı eğitilip karşılaştırılmıştır: "
  "(1) Multinomial Naive Bayes — metin sınıflandırmada hızlı ve güçlü bir temel; "
  "(2) Lojistik Regresyon — doğrusal, olasılıksal bir sınıflandırıcı; "
  "(3) Linear SVM — yüksek boyutlu metin verisinde etkili bir kenar tabanlı yöntem "
  "(olasılık üretebilmesi için kalibrasyonla sarılmıştır).")
h("4.4. Değerlendirme", 2)
p(f"Veri seti, sınıf dengesini koruyan biçimde %80 eğitim ({metrics['n_train']} örnek) ve "
  f"%20 test ({metrics['n_test']} örnek) olarak ayrılmıştır. Modeller doğruluk (accuracy) ve "
  "makro-F1 skoru ile değerlendirilmiş, ayrıca karışıklık matrisleri incelenmiştir. "
  "Makro-F1, tüm sınıflara eşit ağırlık verdiği için dengeli veri setinde sağlıklı bir "
  "ölçüttür.")

# 5. Deneysel Sonuçlar
h("5. Deneysel Sonuçlar", 1)
p("Üç modelin test seti üzerindeki başarımı Tablo 2'de verilmiştir.")
mt = doc.add_table(rows=1, cols=3)
mt.style = "Light Grid Accent 1"
hc = mt.rows[0].cells
hc[0].text = "Model"; hc[1].text = "Doğruluk"; hc[2].text = "Makro-F1"
for m in metrics["models"]:
    row = mt.add_row().cells
    star = "  ★" if m["name"] == metrics["best_model"] else ""
    row[0].text = m["name"] + star
    row[1].text = f"{m['accuracy']:.3f}"
    row[2].text = f"{m['macro_f1']:.3f}"
p("Tablo 2. Model karşılaştırması (★ en iyi).", italic=True, size=9)
img("model_karsilastirma.png", 5.8)
p("Şekil 2. Modellerin doğruluk ve makro-F1 karşılaştırması.", italic=True, align="center", size=9)
p(f"En iyi başarımı {metrics['best_model']} modeli sağlamıştır. Üç model de %96'nın "
  "üzerinde doğruluğa ulaşmıştır; bu, dengeli veri setinin ve duyguların ayırt edici kelime "
  "örüntülerinin (örn. 'mutluyum', 'korktum', 'sinirliyim') TF-IDF tarafından iyi "
  "yakalandığını göstermektedir.")
h("5.1. En İyi Modelin Sınıf Bazlı Başarımı", 2)
mono(report_txt)
img("karisiklik_matrisi.png", 5.2)
p("Şekil 3. En iyi modelin karışıklık matrisi.", italic=True, align="center", size=9)
p("Karışıklık matrisi incelendiğinde 'şaşkın' sınıfının neredeyse kusursuz tanındığı, en "
  "yüksek karışmanın 'mutlu' ile 'üzgün' sınıfları arasında olduğu görülmektedir. Bu, kısa "
  "tweet metinlerinde olumlu/olumsuz tonun bazen örtüşebilmesinden kaynaklanır.")

# 6. Örnek Tahminler
h("6. Örnek Tahminler", 1)
p("Eğitilen model, daha önce görülmemiş cümlelerde de tutarlı sonuçlar vermektedir. "
  "Aşağıdaki örnekler doğrudan model çıktısından alınmıştır.")
ornekler = [
    "Bugün sınavı geçtiğimi öğrendim, çok mutluyum!",
    "Bu kadar kötü bir hizmeti hak etmiyorum, gerçekten çok sinirliyim!",
    "Gece tek başıma evdeyken garip sesler duyunca çok korktum.",
    "En yakın arkadaşım başka şehre taşınıyor, çok üzgünüm.",
    "İnanamıyorum, hiç beklemediğim bir sürprizle karşılaştım!",
    "Faturama yine fazladan ücret yansıtılmış, bıktım artık.",
]
et = doc.add_table(rows=1, cols=3)
et.style = "Light Grid Accent 1"
eh = et.rows[0].cells
eh[0].text = "Cümle"; eh[1].text = "Tahmin"; eh[2].text = "Güven"
for s in ornekler:
    r = predict.predict(s)
    top = max(r["proba"], key=r["proba"].get) if r["proba"] else r["emotion"]
    conf = r["proba"].get(top, 0.0)
    row = et.add_row().cells
    row[0].text = s
    row[1].text = f"{r['emoji']} {r['tr']}"
    row[2].text = f"%{conf*100:.0f}"
p("Tablo 3. Örnek cümleler ve model tahminleri.", italic=True, size=9)
p("Son örnekte ('bıktım artık') modelin kararsız kaldığı; öfke ve üzüntü sınıflarının kısa "
  "metinlerde örtüşebildiği gözlenmiştir. Bu, duygu analizinde sıkça karşılaşılan bir zorluktur.")

# 7. Tartışma
h("7. Tartışma ve Sınırlılıklar", 1)
p("Sonuçlar, TF-IDF + geleneksel makine öğrenmesinin Türkçe duygu sınıflandırmada güçlü bir "
  "temel oluşturduğunu doğrulamaktadır; bu bulgu Görmez vd. (2024) ile uyumludur. Ancak bazı "
  "sınırlılıklar mevcuttur: (i) Veri seti tweet'lerden oluştuğundan model, alan-özgü (tweet) "
  "dile uyarlıdır; farklı metin türlerinde başarım düşebilir. (ii) Yüksek doğruluk kısmen "
  "duyguların belirgin anahtar kelimeler içermesinden kaynaklanır; ironi ve örtük duygu "
  "ifadelerinde model yetersiz kalabilir (Tokcaer, 2021). (iii) TF-IDF kelime sırasını ve "
  "bağlamı sınırlı yakalar. Gelecek çalışmada, vize taramasında öne çıkan BERTurk/DistilBERT "
  "gibi transformer tabanlı modellerle karşılaştırma yapılması (Yıldız vd., 2025) ve veri "
  "setinin Plutchik'in sekiz duygusunu kapsayacak şekilde genişletilmesi planlanmaktadır.")

# 8. Sonuç
h("8. Sonuç", 1)
p("Bu projede, Türkçe metinlerde beş temel duyguyu sınıflandıran, uçtan uca ve açık kaynaklı "
  "bir duygu analizi sistemi geliştirilmiştir. Dengeli bir Türkçe tweet veri seti üzerinde "
  f"TF-IDF öznitelikleriyle eğitilen {metrics['best_model']} modeli %{metrics['best_accuracy']*100:.1f} "
  "doğruluk elde etmiştir. Sistem, bir cümlenin duygusunu emoji ve olasılıklarla sunan "
  "etkileşimli bir web arayüzüyle bütünleştirilmiştir. Çalışma, vize literatür taramasında "
  "incelenen yöntemlerin pratik bir uygulamasını ortaya koymakta ve Türkçe duygu analizi için "
  "tekrarlanabilir bir temel sağlamaktadır.")

# Kaynakça
h("Kaynakça", 1)
for ref in [
    "Görmez, Y., Arslan, H. ve Atak, B. (2024). Türkçe metinlerde duygu analizi: Derin öğrenme "
    "yaklaşımlarının ve ön işlem süreçlerinin model performansına etkisi. Fırat Üniversitesi "
    "Mühendislik Bilimleri Dergisi, 36(1), 509-520.",
    "Liu, B. (2012). Sentiment analysis and opinion mining. Morgan & Claypool Publishers.",
    "Tokcaer, S. (2021). Türkçe metinlerde duygu analizi. Journal of Yaşar University, 16(63), "
    "1514-1534.",
    "Yıldız, T. vd. (2025). DistilBERT ve geleneksel makine öğrenmesi modelleri ile duygu "
    "analizi: Performans karşılaştırması. International Journal of Pure and Applied Sciences, 11(2).",
    f"Güven, A. (2024). Turkish Tweet Emotion Dataset. HuggingFace. {metrics['dataset']}",
]:
    par = doc.add_paragraph(ref)
    par.paragraph_format.left_indent = Inches(0.4)
    par.paragraph_format.first_line_indent = Inches(-0.4)

out = os.path.join(ROOT, "rapor.docx")
doc.save(out)
print("Rapor oluşturuldu:", out)
