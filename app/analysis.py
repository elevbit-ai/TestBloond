"""
Test Bloond — educational color-spectrum analysis (study / computer vision only).

This module never diagnoses disease. It only measures image color metrics
for academic demonstration of digital image processing.
"""

from __future__ import annotations

from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image


DISCLAIMER_PT = (
    "AVISO EDUCACIONAL: O Test Bloond é um programa de ESTUDO de visão "
    "computacional e análise cromática de imagens. NÃO é dispositivo médico, "
    "NÃO diagnostica HIV nem qualquer outra doença, e NÃO substitui exames "
    "laboratoriais nem orientação de profissionais de saúde."
)

DISCLAIMER_EN = (
    "EDUCATIONAL NOTICE: Test Bloond is a STUDY tool for computer vision and "
    "image color analysis. It is NOT a medical device, does NOT diagnose HIV "
    "or any disease, and does NOT replace laboratory tests or clinical care."
)


@dataclass
class ColorReport:
    """Structured educational report of chromatic metrics."""

    source_file: str
    width: int
    height: int
    mean_rgb: tuple[float, float, float]
    std_rgb: tuple[float, float, float]
    dominant_rgb: tuple[int, int, int]
    mean_hsv: tuple[float, float, float]
    red_channel_share: float
    green_channel_share: float
    blue_channel_share: float
    brightness: float
    saturation_index: float
    red_dominance_score: float
    spectrum_bins: dict[str, float]
    educational_summary_pt: str
    educational_summary_en: str
    disclaimer_pt: str = DISCLAIMER_PT
    disclaimer_en: str = DISCLAIMER_EN

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _rgb_to_hsv_vectorized(r: np.ndarray, g: np.ndarray, b: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Convert 0–255 RGB arrays to HSV (H 0–360, S/V 0–1)."""
    rf = r.astype(np.float64) / 255.0
    gf = g.astype(np.float64) / 255.0
    bf = b.astype(np.float64) / 255.0
    cmax = np.maximum(np.maximum(rf, gf), bf)
    cmin = np.minimum(np.minimum(rf, gf), bf)
    delta = cmax - cmin

    h = np.zeros_like(cmax)
    mask = delta > 1e-9
    rmax = mask & (cmax == rf)
    gmax = mask & (cmax == gf) & ~rmax
    bmax = mask & (cmax == bf) & ~rmax & ~gmax
    h[rmax] = (60 * (((gf[rmax] - bf[rmax]) / delta[rmax]) % 6))
    h[gmax] = (60 * (((bf[gmax] - rf[gmax]) / delta[gmax]) + 2))
    h[bmax] = (60 * (((rf[bmax] - gf[bmax]) / delta[bmax]) + 4))

    s = np.zeros_like(cmax)
    nonzero = cmax > 1e-9
    s[nonzero] = delta[nonzero] / cmax[nonzero]
    v = cmax
    return h, s, v


def _spectrum_bins(h: np.ndarray, s: np.ndarray, min_sat: float = 0.12) -> dict[str, float]:
    """Share of sufficiently saturated pixels in hue bands (educational spectrum)."""
    mask = s >= min_sat
    if not np.any(mask):
        return {
            "vermelho": 0.0,
            "laranja": 0.0,
            "amarelo": 0.0,
            "verde": 0.0,
            "ciano": 0.0,
            "azul": 0.0,
            "violeta": 0.0,
            "acinzentado": 100.0,
        }

    hh = h[mask]
    total = float(hh.size)
    bands = {
        "vermelho": ((hh < 15) | (hh >= 345)),
        "laranja": (hh >= 15) & (hh < 45),
        "amarelo": (hh >= 45) & (hh < 75),
        "verde": (hh >= 75) & (hh < 165),
        "ciano": (hh >= 165) & (hh < 195),
        "azul": (hh >= 195) & (hh < 255),
        "violeta": (hh >= 255) & (hh < 345),
    }
    result = {name: float(np.sum(m) / total * 100.0) for name, m in bands.items()}
    gray_share = float((~mask).sum() / h.size * 100.0)
    result["acinzentado"] = gray_share
    return result


def _dominant_color(r: np.ndarray, g: np.ndarray, b: np.ndarray, bins: int = 24) -> tuple[int, int, int]:
    """Approximate dominant color via coarse RGB histogram peak."""
    rq = np.clip((r.astype(np.int32) * bins) // 256, 0, bins - 1)
    gq = np.clip((g.astype(np.int32) * bins) // 256, 0, bins - 1)
    bq = np.clip((b.astype(np.int32) * bins) // 256, 0, bins - 1)
    keys = rq * bins * bins + gq * bins + bq
    counts = np.bincount(keys.ravel(), minlength=bins**3)
    peak = int(np.argmax(counts))
    br = peak // (bins * bins)
    bg = (peak // bins) % bins
    bb = peak % bins
    scale = 255 / max(bins - 1, 1)
    return (
        int(round(br * scale)),
        int(round(bg * scale)),
        int(round(bb * scale)),
    )


def _educational_summaries(
    red_dom: float,
    brightness: float,
    sat: float,
    spectrum: dict[str, float],
) -> tuple[str, str]:
    top = max(
        ((k, v) for k, v in spectrum.items() if k != "acinzentado"),
        key=lambda x: x[1],
        default=("—", 0.0),
    )

    pt = (
        f"Análise educacional de imagem: o canal vermelho representa cerca de "
        f"{red_dom:.1f}% da energia RGB média. Brilho médio {brightness:.1f}/255; "
        f"índice de saturação {sat:.2f}. A faixa espectral (matiz) mais presente "
        f"entre pixels saturados é «{top[0]}» (~{top[1]:.1f}%). "
        f"Estes números descrevem apenas propriedades de cor da fotografia — "
        f"não indicam infecção, saúde ou resultado clínico."
    )
    en = (
        f"Educational image analysis: the red channel is about {red_dom:.1f}% of "
        f"mean RGB energy. Mean brightness {brightness:.1f}/255; saturation index "
        f"{sat:.2f}. Among saturated pixels, the strongest hue band is «{top[0]}» "
        f"(~{top[1]:.1f}%). These metrics describe photo color only — they do not "
        f"indicate infection, health status, or any clinical result."
    )
    return pt, en


def analyze_image(path: str | Path, max_side: int = 1600) -> ColorReport:
    """
    Load an image and compute educational color-spectrum metrics.

    Images are downscaled for speed while preserving color statistics.
    """
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"Arquivo não encontrado: {path}")

    img = Image.open(path).convert("RGB")
    w, h = img.size
    if max(w, h) > max_side:
        scale = max_side / float(max(w, h))
        img = img.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.Resampling.LANCZOS)

    arr = np.asarray(img, dtype=np.uint8)
    r = arr[:, :, 0].astype(np.float64)
    g = arr[:, :, 1].astype(np.float64)
    b = arr[:, :, 2].astype(np.float64)

    mean_rgb = (float(r.mean()), float(g.mean()), float(b.mean()))
    std_rgb = (float(r.std()), float(g.std()), float(b.std()))
    ssum = mean_rgb[0] + mean_rgb[1] + mean_rgb[2] + 1e-9
    red_share = mean_rgb[0] / ssum * 100.0
    green_share = mean_rgb[1] / ssum * 100.0
    blue_share = mean_rgb[2] / ssum * 100.0
    brightness = float((0.2126 * r + 0.7152 * g + 0.0722 * b).mean())

    hh, ss, vv = _rgb_to_hsv_vectorized(r, g, b)
    mean_hsv = (float(hh.mean()), float(ss.mean()), float(vv.mean()))
    sat_index = float(ss.mean())
    red_dom = float(
        np.mean((r > g) & (r > b) & (r > 40)) * 100.0
    )
    spectrum = _spectrum_bins(hh, ss)
    dominant = _dominant_color(
        arr[:, :, 0].ravel(),
        arr[:, :, 1].ravel(),
        arr[:, :, 2].ravel(),
    )
    summary_pt, summary_en = _educational_summaries(red_share, brightness, sat_index, spectrum)

    return ColorReport(
        source_file=str(path.resolve()),
        width=w,
        height=h,
        mean_rgb=tuple(round(x, 2) for x in mean_rgb),  # type: ignore[arg-type]
        std_rgb=tuple(round(x, 2) for x in std_rgb),  # type: ignore[arg-type]
        dominant_rgb=dominant,
        mean_hsv=(round(mean_hsv[0], 2), round(mean_hsv[1], 4), round(mean_hsv[2], 4)),
        red_channel_share=round(red_share, 2),
        green_channel_share=round(green_share, 2),
        blue_channel_share=round(blue_share, 2),
        brightness=round(brightness, 2),
        saturation_index=round(sat_index, 4),
        red_dominance_score=round(red_dom, 2),
        spectrum_bins={k: round(v, 2) for k, v in spectrum.items()},
        educational_summary_pt=summary_pt,
        educational_summary_en=summary_en,
    )


def save_histogram_png(path: str | Path, out_png: str | Path) -> Path:
    """Save RGB histogram chart for educational visualization."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    path = Path(path)
    out_png = Path(out_png)
    img = Image.open(path).convert("RGB")
    arr = np.asarray(img)
    fig, ax = plt.subplots(figsize=(8, 4), dpi=140)
    colors = ("#e74c3c", "#27ae60", "#3498db")
    labels = ("R", "G", "B")
    for i, (c, lab) in enumerate(zip(colors, labels)):
        hist, bins = np.histogram(arr[:, :, i].ravel(), bins=64, range=(0, 256))
        ax.plot(bins[:-1], hist, color=c, label=lab, linewidth=1.6)
    ax.set_title("Test Bloond — histograma RGB (estudo)")
    ax.set_xlabel("Intensidade (0–255)")
    ax.set_ylabel("Pixels")
    ax.legend()
    ax.grid(True, alpha=0.25)
    fig.tight_layout()
    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png)
    plt.close(fig)
    return out_png
