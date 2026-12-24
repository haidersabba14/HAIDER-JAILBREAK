# -*- mode: python ; coding: utf-8 -*-
from pathlib import Path
ROOT = Path(SPECPATH).resolve().parents[1]
a = Analysis(
    [str(ROOT / "apps/desktop/haider_desktop.py")],
    pathex=[str(ROOT / "apps/desktop")],
    binaries=[],
    datas=[
        (str(ROOT / "data/firmware/catalogue.json"), "data/firmware"),
        (str(ROOT / "research/evidence.json"), "research"),
    ],
    hiddenimports=["compatibility", "diagnostic_parser", "haider_engine"],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="HAIDER-JAILBREAK",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
)
