"""
Test Bloond — desktop study application
Author: Joaquim Pedro de Morais Filho
Site: usacomment.com | Email: zicutake@mail.ru

Educational computer-vision demo for chromatic / spectrum metrics of images.
NOT a medical diagnostic tool.
"""

from __future__ import annotations

import json
import sys
import webbrowser
from datetime import datetime
from pathlib import Path

import customtkinter as ctk
from PIL import Image, ImageTk
from tkinter import filedialog, messagebox

# Allow running from repo root or app folder
APP_DIR = Path(__file__).resolve().parent
ROOT = APP_DIR.parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from analysis import DISCLAIMER_PT, analyze_image, save_histogram_png  # noqa: E402

APP_NAME = "Test Bloond"
AUTHOR = "Joaquim Pedro de Morais Filho"
SITE = "https://usacomment.com"
EMAIL = "zicutake@mail.ru"
VERSION = "1.0.0"


def resource_path(*parts: str) -> Path:
    """Resolve path for source and PyInstaller frozen EXE."""
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        base = Path(sys._MEIPASS)  # type: ignore[attr-defined]
    else:
        base = APP_DIR
    return base.joinpath(*parts)


class TestBloondApp(ctk.CTk):
    def __init__(self) -> None:
        super().__init__()
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.title(f"{APP_NAME} — Estudo · {AUTHOR}")
        self.geometry("1180x760")
        self.minsize(960, 640)

        self.image_path: Path | None = None
        self.preview_photo: ImageTk.PhotoImage | None = None
        self.last_report = None

        self._build_ui()
        self.protocol("WM_DELETE_WINDOW", self.destroy)

    def _build_ui(self) -> None:
        header = ctk.CTkFrame(self, corner_radius=0, fg_color=("#0b1e33", "#0b1e33"))
        header.pack(fill="x")

        title_box = ctk.CTkFrame(header, fg_color="transparent")
        title_box.pack(side="left", padx=20, pady=14)
        ctk.CTkLabel(
            title_box,
            text=APP_NAME,
            font=ctk.CTkFont(size=26, weight="bold"),
        ).pack(anchor="w")
        ctk.CTkLabel(
            title_box,
            text=f"por {AUTHOR}  ·  v{VERSION}  ·  projeto de ESTUDO",
            font=ctk.CTkFont(size=13),
            text_color="#9ec5e8",
        ).pack(anchor="w")

        links = ctk.CTkFrame(header, fg_color="transparent")
        links.pack(side="right", padx=16)
        ctk.CTkButton(links, text="Website", width=100, command=self.open_site).pack(
            side="left", padx=4
        )
        ctk.CTkButton(links, text="Tutorial", width=100, command=self.open_tutorial).pack(
            side="left", padx=4
        )
        ctk.CTkButton(
            links, text="GitHub", width=100, fg_color="#24292f", command=self.open_github
        ).pack(side="left", padx=4)

        warn = ctk.CTkFrame(self, fg_color="#3a1d12", corner_radius=0)
        warn.pack(fill="x")
        ctk.CTkLabel(
            warn,
            text=DISCLAIMER_PT,
            wraplength=1100,
            justify="left",
            font=ctk.CTkFont(size=12),
            text_color="#ffd7b0",
        ).pack(padx=16, pady=10, anchor="w")

        body = ctk.CTkFrame(self, fg_color="transparent")
        body.pack(fill="both", expand=True, padx=16, pady=12)

        left = ctk.CTkFrame(body)
        left.pack(side="left", fill="both", expand=True, padx=(0, 8))

        btns = ctk.CTkFrame(left, fg_color="transparent")
        btns.pack(fill="x", padx=10, pady=10)
        ctk.CTkButton(btns, text="Abrir imagem…", command=self.open_image).pack(
            side="left", padx=4
        )
        ctk.CTkButton(
            btns, text="Analisar espectro de cor", command=self.run_analysis, fg_color="#0e7c66"
        ).pack(side="left", padx=4)
        ctk.CTkButton(
            btns, text="Exportar relatório JSON", command=self.export_json, fg_color="#4a5568"
        ).pack(side="left", padx=4)

        self.preview_label = ctk.CTkLabel(left, text="Nenhuma imagem carregada", height=360)
        self.preview_label.pack(fill="both", expand=True, padx=10, pady=10)

        right = ctk.CTkFrame(body, width=420)
        right.pack(side="right", fill="both", padx=(8, 0))
        right.pack_propagate(False)

        ctk.CTkLabel(
            right,
            text="Resultado em linguagem de estudo",
            font=ctk.CTkFont(size=16, weight="bold"),
        ).pack(anchor="w", padx=14, pady=(14, 4))

        self.result_box = ctk.CTkTextbox(right, wrap="word", font=ctk.CTkFont(size=13))
        self.result_box.pack(fill="both", expand=True, padx=12, pady=8)
        self.result_box.insert(
            "1.0",
            "Como usar (estudo):\n"
            "1) Abra uma imagem nítida (preferência 4K / alta resolução).\n"
            "2) Clique em «Analisar espectro de cor».\n"
            "3) Leia o resumo educacional e as métricas RGB/HSV.\n\n"
            "O sistema calcula brilho, saturação, canais de cor e faixas de matiz.\n"
            "Não emite diagnóstico médico.\n\n"
            f"Autor: {AUTHOR}\n"
            f"Site: {SITE}\n"
            f"E-mail: {EMAIL}\n",
        )
        self.result_box.configure(state="disabled")

        footer = ctk.CTkLabel(
            self,
            text=f"{APP_NAME} © {AUTHOR} · {EMAIL} · {SITE} · Somente uso educacional",
            font=ctk.CTkFont(size=11),
            text_color="#7a8fa3",
        )
        footer.pack(pady=(0, 8))

    def open_site(self) -> None:
        webbrowser.open(SITE)

    def open_tutorial(self) -> None:
        candidates = [
            ROOT / "website" / "tutorial.html",
            ROOT / "docs" / "TUTORIAL.md",
            resource_path("website", "tutorial.html"),
        ]
        for p in candidates:
            if p.is_file():
                webbrowser.open(p.resolve().as_uri())
                return
        messagebox.showinfo(
            APP_NAME,
            "Tutorial: abra website/tutorial.html ou docs/TUTORIAL.md na pasta do projeto.",
        )

    def open_github(self) -> None:
        # Updated after push if remote exists
        remote = ROOT / ".git" / "config"
        url = "https://github.com"
        if remote.is_file():
            text = remote.read_text(encoding="utf-8", errors="ignore")
            for line in text.splitlines():
                if "url =" in line and "github.com" in line:
                    url = line.split("url =", 1)[1].strip().replace(".git", "")
                    if url.startswith("git@"):
                        url = url.replace("git@github.com:", "https://github.com/")
                    break
        webbrowser.open(url)

    def open_image(self) -> None:
        path = filedialog.askopenfilename(
            title="Selecionar imagem para estudo cromático",
            filetypes=[
                ("Imagens", "*.jpg;*.jpeg;*.png;*.bmp;*.webp;*.tif;*.tiff"),
                ("Todos", "*.*"),
            ],
        )
        if not path:
            return
        self.image_path = Path(path)
        self._show_preview(self.image_path)
        self._set_result(
            f"Imagem carregada:\n{self.image_path}\n\n"
            "Clique em «Analisar espectro de cor» para processar.\n\n"
            + DISCLAIMER_PT
        )

    def _show_preview(self, path: Path) -> None:
        img = Image.open(path).convert("RGB")
        img.thumbnail((720, 480), Image.Resampling.LANCZOS)
        self.preview_photo = ImageTk.PhotoImage(img)
        self.preview_label.configure(image=self.preview_photo, text="")

    def _set_result(self, text: str) -> None:
        self.result_box.configure(state="normal")
        self.result_box.delete("1.0", "end")
        self.result_box.insert("1.0", text)
        self.result_box.configure(state="disabled")

    def run_analysis(self) -> None:
        if not self.image_path or not self.image_path.is_file():
            messagebox.showwarning(APP_NAME, "Abra uma imagem primeiro.")
            return
        try:
            report = analyze_image(self.image_path)
            self.last_report = report
            hist_dir = ROOT / "exports"
            hist_dir.mkdir(exist_ok=True)
            hist_path = hist_dir / f"histograma_{datetime.now():%Y%m%d_%H%M%S}.png"
            try:
                save_histogram_png(self.image_path, hist_path)
            except Exception:
                hist_path = None

            lines = [
                "=== TEST BLOOND — RELATÓRIO DE ESTUDO ===",
                f"Autor: {AUTHOR}",
                f"Arquivo: {report.source_file}",
                f"Resolução original: {report.width} × {report.height} px",
                "",
                "— Linguagem de estudo (PT) —",
                report.educational_summary_pt,
                "",
                "— Study language (EN) —",
                report.educational_summary_en,
                "",
                "— Métricas cromáticas —",
                f"RGB médio: {report.mean_rgb}",
                f"RGB desvio: {report.std_rgb}",
                f"Cor dominante (aprox.): {report.dominant_rgb}",
                f"HSV médio (H,S,V): {report.mean_hsv}",
                f"Participação R/G/B: {report.red_channel_share}% / "
                f"{report.green_channel_share}% / {report.blue_channel_share}%",
                f"Brilho: {report.brightness}",
                f"Saturação: {report.saturation_index}",
                f"Score de pixels com vermelho dominante: {report.red_dominance_score}%",
                "",
                "— Espectro de matiz (pixels saturados) —",
            ]
            for k, v in report.spectrum_bins.items():
                lines.append(f"  {k}: {v}%")
            lines += [
                "",
                DISCLAIMER_PT,
                "",
                f"Contato: {EMAIL} | {SITE}",
            ]
            if hist_path:
                lines.append(f"Histograma salvo em: {hist_path}")
            self._set_result("\n".join(lines))
        except Exception as exc:
            messagebox.showerror(APP_NAME, f"Erro na análise:\n{exc}")

    def export_json(self) -> None:
        if not self.last_report:
            messagebox.showwarning(APP_NAME, "Execute uma análise antes de exportar.")
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON", "*.json")],
            initialfile=f"test_bloond_report_{datetime.now():%Y%m%d_%H%M%S}.json",
        )
        if not path:
            return
        payload = {
            "app": APP_NAME,
            "version": VERSION,
            "author": AUTHOR,
            "contact": {"email": EMAIL, "website": SITE},
            "purpose": "educational_color_spectrum_study_only",
            "medical_use": False,
            "generated_at": datetime.now().isoformat(timespec="seconds"),
            "report": self.last_report.to_dict(),
        }
        Path(path).write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        messagebox.showinfo(APP_NAME, f"Relatório salvo:\n{path}")


def main() -> None:
    app = TestBloondApp()
    app.mainloop()


if __name__ == "__main__":
    main()
