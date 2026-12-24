# HAIDER JAILBREAK Desktop Edition

A dependency-free Python/Tkinter desktop prototype for Windows, macOS, and Linux.

## Current features
- Dark black/blue desktop interface.
- Opens a diagnostic text file selected by the user.
- Strictly validates the documented `model=` and `firmware=` fields.
- HAIDER Engine v0.4.0 orchestrates offline evidence assessment and emits structured JSON.
- Displays evidence status without promoting community claims to device-tested compatibility.
- Rejects malformed, duplicate, unknown, oversized, and invalid fields.

## Run the desktop interface
Python 3.10+ with Tkinter available:

```sh
python apps/desktop/haider_desktop.py
```

## Run the official offline engine
Create a text file with the following format:

```ini
model=PS4 Fat
firmware=13.52
```

Then run from the repository root:

```sh
python -m apps.desktop.haider_engine path/to/console-report.txt
```

Optional evidence paths:

```sh
python -m apps.desktop.haider_engine path/to/console-report.txt --catalogue data/firmware/catalogue.json --evidence research/evidence.json
```

The JSON output identifies the exact model/firmware pair, evidence status, source links, and next research-review step.

## Safety and limitations
This app reads only a local file that the user explicitly selects. It does not discover, connect to, or probe a PS4. The engine does not execute exploits, payloads, kernel modifications, or GoldHEN. A parsed model/firmware pair and community research are not evidence of jailbreak compatibility. The engine is an offline diagnostic and evidence-assessment component, not a functioning jailbreak.
