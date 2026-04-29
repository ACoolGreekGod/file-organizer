"""
File Organizer & Automation Tool
Author: Mohamed Khalil Feguir
Description: Automatically organizes files in a target directory by type,
             generates reports, and logs all activity.
"""

import os
import shutil
import logging
import argparse
from datetime import datetime
from pathlib import Path
from collections import defaultdict

# ── Logging Setup ────────────────────────────────────────────────────────────

LOG_DIR = Path(__file__).parent / "logs"
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(LOG_DIR / f"organizer_{datetime.now().strftime('%Y%m%d')}.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# ── File Type Categories ─────────────────────────────────────────────────────

FILE_CATEGORIES = {
    "Images":      [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico"],
    "Videos":      [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm"],
    "Audio":       [".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"],
    "Documents":   [".pdf", ".doc", ".docx", ".txt", ".odt", ".rtf", ".md"],
    "Spreadsheets":[".xls", ".xlsx", ".csv", ".ods"],
    "Presentations":[".ppt", ".pptx", ".odp"],
    "Archives":    [".zip", ".tar", ".gz", ".rar", ".7z", ".bz2"],
    "Code":        [".py", ".js", ".ts", ".html", ".css", ".java", ".cpp", ".c",
                    ".sh", ".bash", ".json", ".xml", ".yaml", ".yml", ".sql"],
    "Executables": [".exe", ".msi", ".dmg", ".pkg", ".deb", ".rpm"],
    "Fonts":       [".ttf", ".otf", ".woff", ".woff2"],
}

def get_category(extension: str) -> str:
    """Return the category name for a given file extension."""
    ext = extension.lower()
    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions:
            return category
    return "Misc"


# ── Core Logic ───────────────────────────────────────────────────────────────

def organize_folder(target_dir: str, dry_run: bool = False) -> dict:
    """
    Organize files in target_dir into categorized subfolders.

    Args:
        target_dir: Path to the folder to organize.
        dry_run:    If True, simulate actions without moving any files.

    Returns:
        A summary dict with counts and file lists per category.
    """
    target = Path(target_dir).resolve()

    if not target.exists():
        logger.error(f"Directory not found: {target}")
        raise FileNotFoundError(f"Directory not found: {target}")

    logger.info(f"{'[DRY RUN] ' if dry_run else ''}Starting organization of: {target}")

    summary = defaultdict(list)
    skipped = []

    for file_path in target.iterdir():
        # Skip directories and hidden files
        if file_path.is_dir() or file_path.name.startswith("."):
            continue

        category = get_category(file_path.suffix)
        dest_dir = target / category

        if not dry_run:
            dest_dir.mkdir(exist_ok=True)

        dest_path = dest_dir / file_path.name

        # Handle filename conflicts
        if dest_path.exists():
            timestamp = datetime.now().strftime("%H%M%S")
            stem = file_path.stem
            suffix = file_path.suffix
            dest_path = dest_dir / f"{stem}_{timestamp}{suffix}"
            logger.warning(f"Conflict resolved: {file_path.name} → {dest_path.name}")

        if not dry_run:
            shutil.move(str(file_path), str(dest_path))
            logger.info(f"Moved: {file_path.name} → {category}/")
        else:
            logger.info(f"[DRY RUN] Would move: {file_path.name} → {category}/")

        summary[category].append(file_path.name)

    return dict(summary)


# ── Report Generator ─────────────────────────────────────────────────────────

def generate_report(summary: dict, target_dir: str, dry_run: bool = False) -> str:
    """Generate a human-readable report of the organization results."""

    report_dir = Path(__file__).parent / "reports"
    report_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = report_dir / f"report_{timestamp}.txt"

    total_files = sum(len(files) for files in summary.values())

    lines = [
        "=" * 60,
        "       FILE ORGANIZER — SUMMARY REPORT",
        "=" * 60,
        f"  Target Directory : {target_dir}",
        f"  Date & Time      : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"  Mode             : {'DRY RUN (no files moved)' if dry_run else 'LIVE'}",
        f"  Total Files      : {total_files}",
        "=" * 60,
        "",
    ]

    if not summary:
        lines.append("  No files found to organize.")
    else:
        for category, files in sorted(summary.items()):
            lines.append(f"  📁 {category} ({len(files)} file{'s' if len(files) != 1 else ''})")
            for f in files:
                lines.append(f"      • {f}")
            lines.append("")

    lines += [
        "=" * 60,
        "  Report generated by File Organizer — github.com/khalilfk",
        "=" * 60,
    ]

    report_text = "\n".join(lines)

    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report_text)

    logger.info(f"Report saved: {report_path}")
    return report_text


# ── CLI Entry Point ───────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Automatically organize files in a folder by type."
    )
    parser.add_argument(
        "directory",
        nargs="?",
        default=".",
        help="Path to the folder to organize (default: current directory)"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Simulate organization without moving any files"
    )
    parser.add_argument(
        "--no-report",
        action="store_true",
        help="Skip generating the summary report"
    )

    args = parser.parse_args()

    try:
        summary = organize_folder(args.directory, dry_run=args.dry_run)

        if not args.no_report:
            report = generate_report(summary, args.directory, dry_run=args.dry_run)
            print("\n" + report)
        else:
            total = sum(len(f) for f in summary.values())
            print(f"\n✅ Done. {total} file(s) organized across {len(summary)} category/categories.")

    except FileNotFoundError as e:
        logger.error(str(e))
        exit(1)


if __name__ == "__main__":
    main()
