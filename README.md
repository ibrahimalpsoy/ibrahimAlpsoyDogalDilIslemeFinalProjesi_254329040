# Türkçe Duygu Analizi

Bu proje, Doğal Dil İşleme dersi için hazırladığım final projesidir. Projede, yazılan bir Türkçe cümlenin hangi duyguyu taşıdığını otomatik olarak tahmin eden bir program geliştirdim.

Program, verilen cümleyi şu 5 duygudan birine ayırıyor:

😊 Mutlu — 😠 Kızgın — 😨 Korku — 😢 Üzgün — 😲 Şaşkın

Bu 5 duygu, vize ödevimde incelediğim Plutchik'in 8 temel duygusundan 5'ine karşılık geliyor.

## Kullandığım veri seti

Açık kaynaklı, hazır bir Türkçe veri seti kullandım: **anilguven/turkish_tweet_emotion_dataset** (HuggingFace). Veri setinde 4000 Türkçe tweet bulunuyor ve her duygudan 800'er örnek olduğu için dengeli. Veri seti, program ilk kez çalıştırıldığında otomatik olarak indiriliyor.

## Nasıl çalışıyor

1. **Metin temizleme:** cümleyi küçük harfe çeviriyorum; bağlantıları, sayıları ve noktalama işaretlerini ayıklıyorum.
2. **Öznitelik çıkarımı:** temizlenen metni TF-IDF yöntemiyle sayısal bir vektöre dönüştürüyorum.
3. **Sınıflandırma:** üç farklı modeli eğitip karşılaştırıyorum — Naive Bayes, Lojistik Regresyon ve Linear SVM.

## Sonuçlar

Veriyi %80 eğitim, %20 test olarak ayırdım. Üç modelin de doğruluğu %96'nın üzerinde çıktı; en iyi sonucu Linear SVM verdi.

| Model | Doğruluk |
|---|---|
| Naive Bayes | %96.0 |
| Lojistik Regresyon | %96.9 |
| Linear SVM (en iyi) | %97.1 |

Grafikler (karışıklık matrisi, model karşılaştırması, sınıf dağılımı) `ciktilar/` klasöründe.

## Nasıl çalıştırılır

En kolay yöntem, tek komut:

```bash
./calistir.sh
```

Bu komut gerekli kütüphaneleri kuruyor ve web arayüzünü başlatıyor. Ardından tarayıcıdan **http://localhost:8501** adresine girip bir cümle yazabilirsin.

Tek bir cümleyi hızlıca denemek için:

```bash
./calistir.sh tahmin "bugün çok mutluyum"
```

Modeli yeniden eğitmek için:

```bash
./calistir.sh egit
```

## Klasör yapısı

- `uygulama.py` — web arayüzü (Streamlit)
- `kod/` — kaynak kodlar (ayarlar, onisleme, veriseti, egitim, tahmin, gorseller)
- `veri/` — veri seti
- `model/` — eğitilmiş model
- `ciktilar/` — grafikler ve sonuç dosyaları
- `belgeler/` — rapor ve sunumu üreten yardımcı kodlar

## Not

Veri seti (anilguven/turkish_tweet_emotion_dataset, HuggingFace) yalnızca bu ders projesi kapsamında kullanılmıştır.
