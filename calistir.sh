#!/usr/bin/env bash
# 🎭 Türkçe Duygu Analizi — tek komutla başlatma scripti
#
# Kullanım:
#   ./calistir.sh                 -> web demosunu açar (ÖNERİLEN)
#   ./calistir.sh tahmin "cümle"  -> tek bir cümlenin duygusunu söyler
#   ./calistir.sh egit            -> modeli sıfırdan yeniden eğitir
#
# Not: Gerekli kütüphaneler proje içindeki ".libs" klasörüne kurulur;
#      sistemine hiçbir şey bulaşmaz, sadece bir kez kurulum yapılır.
set -e
cd "$(dirname "$0")"
LIBS="$PWD/.libs"
PY=python3

echo "============================================"
echo "  🎭  Türkçe Metinde Duygu Analizi"
echo "============================================"

# 1) Kütüphaneler kurulu değilse bir kerelik kur
if [ ! -f "$LIBS/.kuruldu" ]; then
  echo "📦 Gerekli kütüphaneler ilk kez kuruluyor..."
  echo "   (Birkaç dakika sürebilir — bu işlem YALNIZCA BİR KEZ yapılır.)"
  "$PY" -m pip install --quiet --target "$LIBS" -r gereksinimler.txt
  touch "$LIBS/.kuruldu"
  echo "✅ Kurulum tamamlandı."
fi
export PYTHONPATH="$LIBS"

# streamlit ilk açılışta e-posta sormasın diye boş bırak
mkdir -p "$HOME/.streamlit"
[ -f "$HOME/.streamlit/credentials.toml" ] || printf '[general]\nemail=""\n' > "$HOME/.streamlit/credentials.toml"

# 2) Komuta göre çalıştır
case "${1:-demo}" in
  demo)
    echo "🌐 Web demosu başlatılıyor..."
    echo "   👉 Tarayıcında şu adresi aç:  http://localhost:8501"
    echo "   (3000 DEĞİL — 8501. Kapatmak için bu pencerede Ctrl+C.)"
    exec "$PY" -m streamlit run uygulama.py
    ;;
  tahmin)
    shift
    exec "$PY" kod/tahmin.py "$@"
    ;;
  egit)
    exec "$PY" kod/egitim.py
    ;;
  *)
    echo "Kullanım: ./calistir.sh [demo | tahmin \"cümle\" | egit]"
    exit 1
    ;;
esac
