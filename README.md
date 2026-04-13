# 弈星 NLU 数据处理工具 (Yixing NLU Tool)

A PyQt5 desktop application for processing, testing, and managing multilingual NLU (Natural Language Understanding) training data across 14 languages.

## Features

- **Data Cleaning**: Validate and clean NLU annotation files (NER + intent labels)
- **Emoji Cleaning**: Detect and remove emoji characters from training data
- **Sentence Augmentation**: Add unannotated sentences to training sets
- **XLSX ↔ TXT Conversion**: Convert between spreadsheet and plain-text data formats
- **Multilingual Translation Testing**: Translate test queries via Xunfei (讯飞) API and evaluate NLU results
- **Chat Dialog Testing**: Test open-domain chat replies across 14 languages
- **Skin System**: Customizable UI themes with background images and background music

## Supported Languages

Chinese (cn), English (en), Japanese (ja), Russian (ru), French (fr), Spanish (es),
Arabic (ar), Korean (ko), German (de), Thai (th), Vietnamese (vi), Italian (it),
Portuguese (pt), Hindi (hi)

## Project Structure

```
yixing_tool/
├── main.py                    # Entry point
├── ui/
│   ├── main_window.py         # YXWindow — main application window
│   ├── trans_dialog.py        # Translation test dialog
│   ├── chat_dialog.py         # Chat test dialog
│   └── generated/             # Qt Designer generated UI files (pyuic5 output)
│       ├── augtool_ui.py
│       ├── transdlg_ui.py
│       ├── chatdlg_ui.py
│       └── images_rc.py       # Qt resource module (embedded images)
├── core/
│   ├── clean_data.py          # NER/intent data cleaning logic
│   ├── clean_emoji.py         # Emoji detection and removal
│   ├── add_sen.py             # Sentence augmentation
│   ├── xlsx2txt.py            # Format conversion utilities
│   ├── trans_dlg_page.py      # Translation dialog page logic
│   ├── help_page.py           # Help page
│   ├── reply_page.py          # Reply generation page
│   └── nlu_mapper.py          # Sentence mapping, slot/intent name normalization
├── api/
│   ├── config.py              # API credentials and endpoint URLs
│   ├── xunfei_trans.py        # Xunfei translation API wrapper
│   └── xunfei_nlu.py          # Xunfei NLU API wrapper
├── state/
│   ├── __init__.py            # Re-exports all state classes
│   ├── skill_config.py        # skillState — language/skill/slot/intent config
│   └── app_state.py           # All runtime state singletons
└── resources/
    └── source/                # Qt Designer .ui source files
```

## Requirements

```
PyQt5
pandas
openpyxl
requests
tqdm
regex
pygame
```

Install with:

```bash
pip install PyQt5 pandas openpyxl requests tqdm regex pygame
```

## Running

```bash
python main.py
```

> **Note**: Requires `mult.json` (multilingual translation cache) in the working directory at runtime. This file is not included in the repository.

## Building (Windows)

```bash
pyinstaller --onefile --windowed main.py
```

## Configuration

API credentials are stored in [api/config.py](api/config.py). Replace `API_KEY`, `APP_ID`, and `API_SECRET` with your own Xunfei platform credentials before use.

## Notes

- The application is designed for Windows (uses `ctypes.windll` for taskbar icon)
- UI files in `ui/generated/` are generated from `.ui` source files in `resources/source/` using `pyuic5`
- All state is managed via singleton class variables in the `state/` package
