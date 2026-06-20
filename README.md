# Discord Game Spoofer

> **Disclaimer:** This project is provided for **educational purposes only** — to demonstrate how Discord's game detection mechanism works at the process level. The author takes no responsibility for how this tool is used. Use it at your own risk and in compliance with Discord's Terms of Service.

A lightweight Windows GUI tool that fakes Discord's "Now Playing" game presence by spawning a process named after any game executable Discord can detect — without installing or launching the actual game.

---

## How It Works

Discord detects running processes by their executable name and displays them as game activity in your profile. This tool copies itself into a temp folder under the target game's filename and launches it there. Discord sees the process, shows the game as active, and cleans everything up when you stop.

No game files are modified. No network traffic is injected. The temp file is automatically deleted on stop or close.

---

## Requirements

- **Windows 10 / 11** (uses Windows API calls for taskbar and window management)
- **Python 3.8 or higher**
- **tkinter** — included in standard Python installs
- **requests** — only needed for the optional `games.py` utility

Install the optional dependency:

```
pip install requests
```

---

## Installation

1. Download or clone this repository and extract it to any folder.

2. No further installation is required for the main tool. Run directly with Python.

---

## Files

| File | Description |
|---|---|
| `discordGS.py` | **Main application** — the GUI spoofer |
| `games.py` | Utility: fetches Discord's detectable game list and prints `game name → exe` mappings |
| `extracteur.py` | Utility: fetches Discord's detectable game list and exports all `.exe` names to `liste_formatee.txt` |
| `liste_jeux_formatee.txt` | Pre-generated list of all executable names detectable by Discord |
| `game_history.json` | Auto-generated file storing your last 5 used game names |

---

## Usage

### Running the spoofer

```
python discordGS.py
```

A frameless dark-themed window will appear.

### Spoofing a game

1. **Type the target executable name** in the input field.
   - Simple name: `Valorant.exe`
   - With subfolder (for games Discord tracks by subfolder path): `win64/Discovery.exe`, `x64/Cyberpunk2077.exe`
   - The `.exe` extension is added automatically if omitted.

2. Click **LAUNCH GAME** — Discord will show you as playing that game within a few seconds.

3. Click **STOP PROCESS** to end the spoof. The temp file is deleted automatically.

### History

The input field remembers your last 5 used game names. Click or focus the input to open the history dropdown and reselect a previous entry.

### Finding the right executable name

Discord only detects games from its known list. To find the correct executable name for a game:

- Check `liste_jeux_formatee.txt` (pre-generated, may be outdated).
- Run `extracteur.py` to regenerate the list from Discord's live API:
  ```
  python extracteur.py
  ```
  This creates `liste_formatee.txt` with all current detectable executables.
- Run `games.py` to see a `game name → exe` mapping printed in the terminal:
  ```
  pip install requests
  python games.py
  ```

---

## Notes

- The tool creates a copy of itself (or the Python interpreter) in your system's temp folder under the target filename. This copy is used as the spoofed process.
- The spoof only lasts while the process is running. Closing the main window automatically stops it.
- Some antivirus software may flag the exe-copy behavior. This is a false positive — no malicious code is involved.
- Discord may take a few seconds to update your status after launch or stop.

