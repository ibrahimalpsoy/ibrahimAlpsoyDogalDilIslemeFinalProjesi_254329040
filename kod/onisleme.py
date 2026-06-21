"""
preprocess.py — Türkçe metin temizleme (TF-IDF vektörleştirmeden önce).

Adımlar: Türkçe'ye duyarlı küçük harf -> URL/mention/hashtag temizliği ->
sayı ve noktalama temizliği -> fazla boşlukların sadeleştirilmesi.
"""
import re

# 'I'->'ı', 'İ'->'i' gibi Türkçe'ye özgü küçük harf dönüşümü
_TR_LOWER = str.maketrans("IİĞÜŞÖÇ", "ıiğüşöç")

_URL = re.compile(r"http\S+|www\.\S+")
_MENTION = re.compile(r"[@#]\w+")
_DIGIT = re.compile(r"\d+")
_NONWORD = re.compile(r"[^\w\s]", re.UNICODE)   # \w Türkçe harfleri de kapsar
_SPACE = re.compile(r"\s+")


def clean_text(t: str) -> str:
    t = str(t).translate(_TR_LOWER).lower()
    t = _URL.sub(" ", t)
    t = _MENTION.sub(" ", t)
    t = _DIGIT.sub(" ", t)
    t = _NONWORD.sub(" ", t)
    t = _SPACE.sub(" ", t).strip()
    return t
