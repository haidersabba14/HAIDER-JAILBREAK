# HAIDER JAILBREAK Desktop Edition

A dependency-free Python/Tkinter desktop prototype for Windows, macOS, and Linux.

## Current features
- Dark black/blue desktop interface.
- Opens a diagnostic text file selected by the user.
- Strictly validates the documented `model=` and `firmware=` fields.
- Displays only values present in the report.
- Rejects malformed, duplicate, unknown, oversized, and invalid fields.

## Run
Python 3.10+ with Tkinter available:

```sh
python apps/desktop/haider_desktop.py
```

On some Linux distributions, Tkinter is a separate system package (often named `python3-tk`).

## Diagnostic format
```ini
# Optional comment
model=PS4 Fat
firmware=11.00
```

## Safety and limitations
This app reads only a local file that the user explicitly selects. It does not discover, connect to, or probe a PS4. It does not execute exploits, payloads, or GoldHEN. A parsed model/firmware pair is not evidence of jailbreak compatibility. The current release is a desktop diagnostic prototype, not a jailbreak tool.
