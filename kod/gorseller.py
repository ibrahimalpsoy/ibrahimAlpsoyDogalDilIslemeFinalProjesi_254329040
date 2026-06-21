"""
gorseller.py — Karışıklık matrisi, model karşılaştırma, sınıf dağılımı ve
olasılık grafikleri. matplotlib "Agg" arka ucu (ekran gerektirmez), PNG üretir.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ayarlar as config

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def _labels(keys):
    return [f"{config.EMOTION_EMOJI[k]} {config.EMOTION_TR[k]}" for k in keys]


def confusion_matrix_plot(cm, keys, out_path, title="Karışıklık Matrisi"):
    labels = _labels(keys)
    fig, ax = plt.subplots(figsize=(6.5, 5.6))
    im = ax.imshow(cm, cmap="Blues")
    ax.set_xticks(range(len(keys)))
    ax.set_xticklabels(labels, rotation=40, ha="right")
    ax.set_yticks(range(len(keys)))
    ax.set_yticklabels(labels)
    ax.set_xlabel("Tahmin edilen")
    ax.set_ylabel("Gerçek")
    thr = cm.max() / 2 if cm.max() > 0 else 0.5
    for i in range(len(keys)):
        for j in range(len(keys)):
            ax.text(j, i, int(cm[i, j]), ha="center", va="center",
                    color="white" if cm[i, j] > thr else "black", fontsize=10)
    ax.set_title(title, fontsize=13)
    fig.colorbar(im, fraction=0.046, pad=0.04)
    fig.tight_layout()
    fig.savefig(out_path, dpi=130)
    plt.close(fig)
    return out_path


def model_comparison_plot(results, out_path, title="Model Karşılaştırması"):
    names = [r["name"] for r in results]
    acc = [r["accuracy"] for r in results]
    f1 = [r["macro_f1"] for r in results]
    x = np.arange(len(names))
    w = 0.38
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    b1 = ax.bar(x - w / 2, acc, w, label="Doğruluk", color="#5B8DEF")
    b2 = ax.bar(x + w / 2, f1, w, label="Makro-F1", color="#F4B400")
    ax.set_xticks(x)
    ax.set_xticklabels(names)
    ax.set_ylim(0, 1)
    ax.set_ylabel("Skor")
    ax.set_title(title, fontsize=13)
    ax.legend()
    for b in list(b1) + list(b2):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.01,
                f"{b.get_height():.2f}", ha="center", fontsize=8)
    fig.tight_layout()
    fig.savefig(out_path, dpi=130)
    plt.close(fig)
    return out_path


def class_distribution_plot(counts: dict, out_path, title="Veri Seti Sınıf Dağılımı"):
    keys = [k for k in config.EMOTION_KEYS if k in counts]
    labels = _labels(keys)
    vals = [counts[k] for k in keys]
    colors = [config.EMOTION_COLOR[k] for k in keys]
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(labels, vals, color=colors)
    ax.set_ylabel("Tweet sayısı")
    ax.set_title(title, fontsize=13)
    for i, v in enumerate(vals):
        ax.text(i, v + max(vals) * 0.01, str(v), ha="center", fontsize=9)
    fig.tight_layout()
    fig.savefig(out_path, dpi=130)
    plt.close(fig)
    return out_path


def proba_bar(proba: dict, out_path, title="Duygu Olasılıkları"):
    keys = sorted(proba, key=lambda k: proba[k])
    labels = _labels(keys)
    vals = [proba[k] for k in keys]
    colors = [config.EMOTION_COLOR[k] for k in keys]
    fig, ax = plt.subplots(figsize=(6, 3.6))
    ax.barh(labels, vals, color=colors)
    ax.set_xlim(0, 1)
    ax.set_xlabel("Olasılık")
    ax.set_title(title, fontsize=12)
    fig.tight_layout()
    fig.savefig(out_path, dpi=130)
    plt.close(fig)
    return out_path
