# HAIDER JAILBREAK Desktop Edition

A dependency-free Python/Tkinter diagnostic and evidence-review application for Windows, macOS, and Linux.

## Features
- Black/blue desktop interface.
- Imports a user-selected local text report containing `model=` and `firmware=`; optional `model_code=` and `firmware_source=` are supported.
- Uses the HAIDER Engine v0.5.0 assessment core.
- Displays evidence status and source references.
- Exports the assessment as a portable JSON file.
- Rejects malformed, duplicate, unknown, oversized, and invalid report fields; validates supported CUH model-code families against the selected PS4 family.

## Run
Python 3.10+ with Tkinter available:

```sh
python apps/desktop/haider_desktop.py
```

## Report format
```ini
model=PS4 Fat
firmware=13.52
model_code=CUH-1216A
firmware_source=system-settings
```

## Command-line mode
```sh
python -m apps.desktop.haider_engine path/to/console-report.txt
```

## Safety and limitations
All input is user-supplied. The application does not discover, connect to, or probe a PS4. It does not execute exploits, payloads, kernel modifications, or GoldHEN. Community evidence is not hardware verification. Exporting a report does not confirm jailbreak functionality.
