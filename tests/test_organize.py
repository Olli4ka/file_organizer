import pytest

from app.services.organize import organize_folder


def test_organize_folder_moves_files(tmp_path):
    # Create test files
    (tmp_path / "photo.jpg").write_text("image")
    (tmp_path / "report.pdf").write_text("document")
    (tmp_path / "music.mp3").write_text("audio")

    # Run organization
    result = organize_folder(str(tmp_path))

    # Check moved files
    assert len(result["moved"]) == 3
    assert len(result["skipped"]) == 0
    assert len(result["errors"]) == 0

    assert (tmp_path / "Images" / "photo.jpg").exists()
    assert (tmp_path / "Documents" / "report.pdf").exists()
    assert (tmp_path / "Music" / "music.mp3").exists()

    # Original files should no longer exist
    assert not (tmp_path / "photo.jpg").exists()
    assert not (tmp_path / "report.pdf").exists()
    assert not (tmp_path / "music.mp3").exists()


def test_organize_folder_skips_existing_files(tmp_path):
    # Create source and destination files
    (tmp_path / "photo.jpg").write_text("new image")

    images_folder = tmp_path / "Images"
    images_folder.mkdir()

    existing_file = images_folder / "photo.jpg"
    existing_file.write_text("existing image")

    # Run organization
    result = organize_folder(str(tmp_path))

    # Check skipped file
    assert len(result["moved"]) == 0
    assert len(result["skipped"]) == 1
    assert len(result["errors"]) == 0

    assert result["skipped"][0]["name"] == "photo.jpg"
    assert result["skipped"][0]["reason"] == ("A file with this name already exists.")

    # Neither file should be overwritten or deleted
    assert (tmp_path / "photo.jpg").read_text() == "new image"
    assert existing_file.read_text() == "existing image"


def test_organize_folder_skips_directories(tmp_path):
    # Create a nested directory
    nested_folder = tmp_path / "MyFolder"
    nested_folder.mkdir()

    (nested_folder / "photo.jpg").write_text("image")

    # Run organization
    result = organize_folder(str(tmp_path))

    assert len(result["moved"]) == 0
    assert len(result["skipped"]) == 0
    assert len(result["errors"]) == 0

    # Nested directory should remain untouched
    assert nested_folder.exists()
    assert (nested_folder / "photo.jpg").exists()


def test_organize_folder_nonexistent_path(tmp_path):
    folder = tmp_path / "nonexistent"

    with pytest.raises(FileNotFoundError):
        organize_folder(str(folder))


def test_organize_folder_file_instead_of_directory(tmp_path):
    file_path = tmp_path / "document.txt"
    file_path.write_text("test")

    with pytest.raises(NotADirectoryError):
        organize_folder(str(file_path))


def test_organize_folder_skips_symbolic_links(tmp_path):
    target_file = tmp_path / "photo.jpg"
    target_file.write_text("test image")

    symlink = tmp_path / "photo_link.jpg"

    try:
        symlink.symlink_to(target_file)
    except OSError:
        pytest.skip("Symbolic links are not supported on this system.")

    report = organize_folder(str(tmp_path))

    assert (tmp_path / "Images" / "photo.jpg").exists()
    assert symlink.is_symlink()

    assert len(report["skipped"]) == 1
    assert report["skipped"][0]["name"] == "photo_link.jpg"
    assert report["skipped"][0]["reason"] == ("Symbolic links are not supported.")

    assert len(report["moved"]) == 1
    assert report["moved"][0]["name"] == "photo.jpg"


def test_organize_folder_categorizes_files(tmp_path):
    files = {
        "photo.jpg": "Images",
        "document.pdf": "Documents",
        "archive.zip": "Archives",
        "song.mp3": "Music",
        "script.py": "Scripts",
        "readme.md": "Others",
    }

    for filename in files:
        (tmp_path / filename).write_text("test content")

    report = organize_folder(str(tmp_path))

    assert len(report["moved"]) == len(files)
    assert report["skipped"] == []
    assert report["errors"] == []

    for filename, category in files.items():
        assert (tmp_path / category / filename).exists()


def test_organize_folder_empty_directory(tmp_path):
    report = organize_folder(str(tmp_path))

    assert report["folder_path"] == str(tmp_path)
    assert report["moved"] == []
    assert report["skipped"] == []
    assert report["errors"] == []
