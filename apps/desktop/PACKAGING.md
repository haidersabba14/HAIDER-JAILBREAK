# Desktop Packaging

The Desktop Edition can be packaged as a standalone executable with PyInstaller.

## Automated builds

Run the **HAIDER Desktop Builds** workflow from GitHub Actions, or push a tag matching `desktop-v*`.

The workflow builds independently on:
- Windows: `HAIDER-JAILBREAK.exe`
- macOS: `HAIDER-JAILBREAK`
- Linux: `HAIDER-JAILBREAK`

Each build is uploaded as a GitHub Actions artifact and retained for 30 days.

## Local build

Install Python 3.10+ and PyInstaller:

```sh
python -m pip install pyinstaller
pyinstaller --noconfirm --clean apps/desktop/HAIDER-JAILBREAK.spec
```

The executable is written to the `dist/` directory. The project spec bundles the firmware catalogue and reviewed research register so compatibility reports work after packaging. Build on the target operating system; PyInstaller does not cross-compile native executables.

## Notes

- The application requires a working Tk GUI environment.
- The first launch may take longer because PyInstaller unpacks bundled runtime files.
- Unsigned macOS builds may trigger Gatekeeper warnings.
- These are desktop diagnostic builds, not jailbreak payloads or exploit tools.
