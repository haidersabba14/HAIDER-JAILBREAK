"""HAIDER JAILBREAK Desktop Edition: read-only diagnostic report viewer."""
from __future__ import annotations

import tkinter as tk
import json
import sys
from tkinter import filedialog, messagebox
from pathlib import Path

from diagnostic_parser import parse_report
from haider_engine import evaluate_report

ROOT = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[2]))


class HaiderDesktop(tk.Tk):
    BG = "#080b12"
    PANEL = "#111827"
    BLUE = "#1687ff"
    FG = "#e8f1ff"
    MUTED = "#91a2b8"

    def __init__(self) -> None:
        super().__init__()
        self.title("HAIDER JAILBREAK | Desktop Edition")
        self.geometry("760x520")
        self.minsize(620, 440)
        self.configure(bg=self.BG)

        tk.Label(self, text="HAIDER JAILBREAK", bg=self.BG, fg=self.FG,
                 font=("Segoe UI", 22, "bold")).pack(anchor="w", padx=28, pady=(24, 2))
        tk.Label(self, text="DESKTOP EDITION  •  READ-ONLY DIAGNOSTICS",
                 bg=self.BG, fg=self.BLUE, font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=30)

        panel = tk.Frame(self, bg=self.PANEL, padx=22, pady=20)
        panel.pack(fill="both", expand=True, padx=28, pady=22)
        tk.Label(panel, text="Device report", bg=self.PANEL, fg=self.FG,
                 font=("Segoe UI", 15, "bold")).pack(anchor="w")
        tk.Label(panel, text="Load a local .txt report in the documented key=value format.",
                 bg=self.PANEL, fg=self.MUTED, font=("Segoe UI", 10)).pack(anchor="w", pady=(5, 16))

        tk.Button(panel, text="OPEN DIAGNOSTIC FILE", command=self.open_report,
                  bg=self.BLUE, fg="white", activebackground="#0865c5",
                  relief="flat", padx=16, pady=10,
                  font=("Segoe UI", 9, "bold")).pack(anchor="w")

        self.status = tk.Label(panel, text="No report loaded", bg=self.PANEL,
                               fg=self.MUTED, font=("Segoe UI", 10))
        self.status.pack(anchor="w", pady=(22, 12))
        self.sources = tk.Label(panel, text="", bg=self.PANEL, fg=self.MUTED, justify="left", wraplength=650)
        self.sources.pack(anchor="w", pady=(8, 0))
        self.model = self.value_row(panel, "CONSOLE MODEL")
        self.firmware = self.value_row(panel, "FIRMWARE")
        self.model_code = self.value_row(panel, "MODEL CODE")
        self.firmware_source = self.value_row(panel, "FIRMWARE SOURCE")
        self.latest_assessment = None
        self.export_button = tk.Button(panel, text="EXPORT ASSESSMENT JSON", command=self.export_assessment, state="disabled", bg="#26364d", fg=self.FG, relief="flat", padx=14, pady=8, font=("Segoe UI", 9, "bold"))
        self.export_button.pack(anchor="w", pady=(12, 0))
        self.note = tk.Label(panel, text="Compatibility: UNKNOWN — a parsed report does not prove jailbreak support.",
                             bg=self.PANEL, fg="#f4c46b", justify="left",
                             wraplength=650, font=("Segoe UI", 10))
        self.note.pack(anchor="w", pady=(22, 0))
        tk.Label(self, text="No automatic console probing • No exploit or payload execution",
                 bg=self.BG, fg=self.MUTED, font=("Segoe UI", 9)).pack(pady=(0, 18))

    def value_row(self, parent: tk.Widget, label: str) -> tk.Label:
        row = tk.Frame(parent, bg=self.PANEL)
        row.pack(fill="x", pady=7)
        tk.Label(row, text=label, width=18, anchor="w", bg=self.PANEL,
                 fg=self.MUTED, font=("Segoe UI", 9, "bold")).pack(side="left")
        value = tk.Label(row, text="UNKNOWN", anchor="w", bg=self.PANEL,
                         fg=self.FG, font=("Segoe UI", 11, "bold"))
        value.pack(side="left")
        return value

    def open_report(self) -> None:
        selected = filedialog.askopenfilename(
            title="Select diagnostic report",
            filetypes=[("Text reports", "*.txt"), ("All files", "*.*")],
        )
        if not selected:
            return
        self.latest_assessment = None
        self.export_button.configure(state="disabled")
        try:
            raw = Path(selected).read_text(encoding="utf-8")
            data = parse_report(raw)
        except (OSError, UnicodeError, ValueError) as exc:
            messagebox.showerror("Invalid diagnostic report", str(exc))
            self.status.configure(text="Report rejected", fg="#ff7070")
            return
        self.model.configure(text=data.get("model", "NOT PROVIDED"))
        self.firmware.configure(text=data.get("firmware", "NOT PROVIDED"))
        self.model_code.configure(text=data.get("model_code", "NOT PROVIDED"))
        self.firmware_source.configure(text=data.get("firmware_source", "NOT PROVIDED"))
        self.status.configure(text=f"Loaded: {Path(selected).name}", fg="#64d99b")
        if data.get("model") and data.get("firmware"):
            try:
                result = evaluate_report(raw,
                    ROOT / "data/firmware/catalogue.json", ROOT / "research/evidence.json")
                self.latest_assessment = result
                self.export_button.configure(state="normal")
                assessment = result["assessment"]
                self.note.configure(text=f"التقييم: {assessment['status']} — {assessment['message']} | تأكيد الجيلبريك: لا")
                self.sources.configure(text="المصادر: " + (" | ".join(assessment["sources"]) if assessment["sources"] else "لا توجد"))
            except (OSError, ValueError, KeyError) as exc:
                self.note.configure(text=f"تعذر تقييم السجل: {exc}")
        else:
            self.latest_assessment = None
            self.export_button.configure(state="disabled")
            self.note.configure(text="يلزم إدخال الموديل وإصدار Firmware معاً لتقييم سجل البحث.")
            self.sources.configure(text="")


    def export_assessment(self) -> None:
        if self.latest_assessment is None:
            return
        destination = filedialog.asksaveasfilename(title="Export HAIDER assessment", defaultextension=".json", filetypes=[("JSON report", "*.json")])
        if not destination:
            return
        try:
            Path(destination).write_text(json.dumps(self.latest_assessment, ensure_ascii=False, indent=2) + chr(10), encoding="utf-8")
        except OSError as exc:
            messagebox.showerror("Export failed", str(exc))
            return
        self.status.configure(text=f"Assessment exported: {Path(destination).name}", fg="#64d99b")


if __name__ == "__main__":
    HaiderDesktop().mainloop()
