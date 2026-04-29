"""
Tests for File Organizer
"""

import os
import shutil
import pytest
from pathlib import Path
from organizer import organize_folder, get_category, generate_report


# ── Fixtures ─────────────────────────────────────────────────────────────────

@pytest.fixture
def temp_dir(tmp_path):
    """Create a temporary directory with sample files for testing."""
    sample_files = [
        "photo.jpg",
        "document.pdf",
        "script.py",
        "music.mp3",
        "archive.zip",
        "spreadsheet.xlsx",
        "video.mp4",
        "notes.txt",
        "unknown.xyz",
    ]
    for filename in sample_files:
        (tmp_path / filename).touch()
    return tmp_path


# ── Unit Tests ────────────────────────────────────────────────────────────────

class TestGetCategory:
    def test_image_extensions(self):
        assert get_category(".jpg") == "Images"
        assert get_category(".PNG") == "Images"
        assert get_category(".svg") == "Images"

    def test_document_extensions(self):
        assert get_category(".pdf") == "Documents"
        assert get_category(".docx") == "Documents"
        assert get_category(".txt") == "Documents"

    def test_code_extensions(self):
        assert get_category(".py") == "Code"
        assert get_category(".js") == "Code"
        assert get_category(".html") == "Code"

    def test_unknown_extension(self):
        assert get_category(".xyz") == "Misc"
        assert get_category(".randomext") == "Misc"

    def test_no_extension(self):
        assert get_category("") == "Misc"


class TestOrganizeFolder:
    def test_dry_run_moves_nothing(self, temp_dir):
        """Dry run should not move any files."""
        original_files = set(f.name for f in temp_dir.iterdir())
        organize_folder(str(temp_dir), dry_run=True)
        remaining_files = set(f.name for f in temp_dir.iterdir())
        assert original_files == remaining_files

    def test_files_are_moved(self, temp_dir):
        """Files should be moved into category subfolders."""
        summary = organize_folder(str(temp_dir), dry_run=False)
        assert len(summary) > 0
        # Original files should no longer be in root
        root_files = [f for f in temp_dir.iterdir() if f.is_file()]
        assert len(root_files) == 0

    def test_correct_categories(self, temp_dir):
        """Files should be placed in correct category folders."""
        organize_folder(str(temp_dir), dry_run=False)
        assert (temp_dir / "Images" / "photo.jpg").exists()
        assert (temp_dir / "Documents" / "document.pdf").exists()
        assert (temp_dir / "Code" / "script.py").exists()
        assert (temp_dir / "Audio" / "music.mp3").exists()

    def test_nonexistent_directory(self):
        """Should raise FileNotFoundError for invalid path."""
        with pytest.raises(FileNotFoundError):
            organize_folder("/nonexistent/path/xyz")

    def test_summary_counts(self, temp_dir):
        """Summary should correctly count files per category."""
        summary = organize_folder(str(temp_dir), dry_run=False)
        total = sum(len(files) for files in summary.values())
        assert total == 9  # matches sample_files count


class TestGenerateReport:
    def test_report_created(self, temp_dir):
        """Report file should be created after organization."""
        summary = organize_folder(str(temp_dir), dry_run=False)
        report = generate_report(summary, str(temp_dir))
        assert "FILE ORGANIZER" in report
        assert "SUMMARY REPORT" in report

    def test_report_contains_categories(self, temp_dir):
        """Report should list all categories that were found."""
        summary = organize_folder(str(temp_dir), dry_run=False)
        report = generate_report(summary, str(temp_dir))
        for category in summary.keys():
            assert category in report
