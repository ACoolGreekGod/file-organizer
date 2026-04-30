# 📁 File Organizer & Automation Tool

A command-line Python tool that automatically organizes files in any directory by type, generates detailed reports, and logs all activity. Built for real-world automation use cases.

---

## ✨ Features

- **Smart categorization** — sorts files into 11 categories (Images, Videos, Audio, Documents, Code, Archives, and more)
- **Conflict handling** — automatically resolves filename conflicts with timestamps
- **Dry run mode** — preview what will happen before moving anything
- **Automatic logging** — every action is logged with timestamps to `/logs`
- **Report generation** — full summary report saved to `/reports` after each run
- **CLI interface** — simple command-line usage with flags
- **Fully tested** — unit and integration tests with pytest

---

## 📂 Project Structure

```
file-organizer/
│
├── organizer.py          # Main script
├── requirements.txt      # Dependencies
├── README.md
│
├── logs/                 # Auto-generated activity logs
├── reports/              # Auto-generated organization reports
└── tests/
    └── test_organizer.py # Pytest test suite
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/khalilfk/file-organizer.git
cd file-organizer
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the organizer

```bash
# Organize current directory
python organizer.py

# Organize a specific folder
python organizer.py /path/to/your/folder

# Preview without moving files (dry run)
python organizer.py /path/to/folder --dry-run

# Organize without generating a report
python organizer.py /path/to/folder --no-report
```

---

## 📊 Example Output

```
============================================================
       FILE ORGANIZER — SUMMARY REPORT
============================================================
  Target Directory : /Users/khalil/Downloads
  Date & Time      : 2025-09-01 08:32:14
  Mode             : LIVE
  Total Files      : 24
============================================================

  📁 Images (6 files)
      • photo_milan.jpg
      • screenshot.png
      • wallpaper.webp

  📁 Documents (5 files)
      • cv_2025.pdf
      • notes.txt
      • report_q3.docx

  📁 Code (4 files)
      • script.py
      • index.html
      • config.yaml

  📁 Archives (3 files)
      • backup.zip
      • project.tar.gz

  📁 Misc (6 files)
      • unknown.xyz
      ...
============================================================
```

---

## 🧪 Running Tests

```bash
pytest tests/
```

All tests cover:
- File categorization logic
- Dry run behavior (no files moved)
- Correct folder placement per category
- Filename conflict resolution
- Invalid directory handling
- Report generation

---

## 🗂️ File Categories

| Category | Extensions |
|---|---|
| Images | jpg, jpeg, png, gif, bmp, svg, webp |
| Videos | mp4, mkv, avi, mov, wmv, flv |
| Audio | mp3, wav, flac, aac, ogg, m4a |
| Documents | pdf, doc, docx, txt, md, rtf |
| Spreadsheets | xls, xlsx, csv, ods |
| Presentations | ppt, pptx, odp |
| Archives | zip, tar, gz, rar, 7z |
| Code | py, js, html, css, java, cpp, sh, json, yaml |
| Executables | exe, msi, dmg, deb |
| Fonts | ttf, otf, woff |
| Misc | anything else |

---

## 🛠️ Built With

- Python 3.8+
- Standard library only (`os`, `shutil`, `logging`, `argparse`, `pathlib`)
- `pytest` for testing

---

## 👤 Author

**Mohamed Khalil Feguir**
MSc Data Science — University of Milano-Bicocca
- GitHub: [@ACoolGreekGod](https://github.com/ACoolGreekGod)
- Email: khalilfk00@gmail.com

---

## 📄 License

MIT License — free to use, modify, and distribute.
