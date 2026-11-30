from pathlib import Path

import pytest

from app.services.preview import build_preview, get_file_category


def test_get_file_category():
    assert get_file_category(Path("photo.JPG")) == "Images"
    assert get_file_category(Path("report.pdf")) == "Documents"
    assert get_file_category(Path("music.mp3")) == "Music"
    assert get_file_category(Path("script.py")) == "Scripts"
    assert get_file_category(Path("archive.zip")) == "Archives"
    assert get_file_category(Path("notes.xyz")) == "Others"
    assert get_file_category(Path("README")) == "Others"


def test_build_preview(tmp_path):
    (tmp_path / "photo.jpg").write_text("image")
    (tmp_path / "report.pdf").write_text("document")
    (tmp_path / "notes.xyz").write_text("unknown")
    (tmp_path / "README").write_text("text")

    (tmp_path / "subfolder").mkdir()

    result = build_preview(str(tmp_path))

    assert result["folder_path"] == str(tmp_path)
    assert result["total_files"] == 4

    files = {item["name"]: item for item in result["files"]}

    assert files["photo.jpg"]["category"] == "Images"
    assert files["report.pdf"]["category"] == "Documents"
    assert files["notes.xyz"]["category"] == "Others"
    assert files["README"]["category"] == "Others"

    assert "subfolder" not in files


def test_build_preview_nonexistent_folder(tmp_path):
    folder = tmp_path / "nonexistent"

    with pytest.raises(FileNotFoundError):
        build_preview(str(folder))


def test_build_preview_file_instead_of_folder(tmp_path):
    file_path = tmp_path / "document.txt"
    file_path.write_text("test")

    with pytest.raises(NotADirectoryError):
        build_preview(str(file_path))
