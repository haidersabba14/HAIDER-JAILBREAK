"""HAIDER JAILBREAK Desktop Edition: read-only diagnostic report viewer."""
from __future__ import annotations

import re
import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path

MAX_REPORT_BYTES = 4096
ALLOWED_MODELS = {"PS4 Fat", "PS4 Slim", "PS4 Pro"}
VERSION_RE = re.compile(r"^[0-9]+(?:\.[0-9]+)*$")


def parse_report(raw: str) -> dict[str, str]:
    """Parse user-supplied key=value diagnostics; never probes a console."""
    if not isinstance(raw, str) or not raw.strip():
        raise ValueError("Report is empty.")
    if len(raw.encode("utf-8")) > MAX_REPORT_BYTES:
        raise ValueError("Report exceeds 4096 bytes.")

    result: dict[str, str] = {}
    for line_number, original in enumerate(raw.splitlines(), start=1):
        line = original.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise ValueError(f"Line {line_number}: expected key=value.")
        key, value = (part.strip() for part in line.split("=", 1))
        if key not in {"model", "firmware"}:
            raise ValueError(f"Line {line_number}: unknown field '{key}'.")
        if key in result:
            raise ValueError(f"Line {line_number}: duplicate field '{key}'.")
        if not value:
            raise ValueError(f"Line {line_number}: empty value for '{key}'.")
        if key == "model" and value not in ALLOWED_MODELS:
            raise ValueError(f"Line {line_number}: unsupported model.")
        if key == "firmware" and not VERSION_RE.fullmatch(value):
            raise ValueError(f"Line {line_number}: invalid firmware version.")
        result[key] = value

    if not result:
        raise ValueError("No diagnostic fields found.")
    return result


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

        self.model = self.value_row(panel, "CONSOLE MODEL")
        self.firmware = self.value_row(panel, "FIRMWARE")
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
        try:
            raw = Path(selected).read_text(encoding="utf-8")
            data = parse_report(raw)
        except (OSError, UnicodeError, ValueError) as exc:
            messagebox.showerror("Invalid diagnostic report", str(exc))
            self.status.configure(text="Report rejected", fg="#ff7070")
            return

        self.model.configure(text=data.get("model", "NOT PROVIDED"))
        self.firmware.configure(text=data.get("firmware", "NOT PROVIDED"))
        self.status.configure(text=f"Loaded: {Path(selected).name}", fg="#64d99b")


if __name__ == "__main__":
    HaiderDesktop().mainloop()
