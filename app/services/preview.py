from pathlib import Path

FILE_CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".svg"},
    "Documents": {".pdf", ".docx", ".txt", ".xlsx", ".pptx"},
    "Archives": {".zip", ".rar", ".7z", ".tar"},
    "Music": {".mp3", ".wav", ".flac"},
    "Scripts": {".py", ".js", ".html"},
}


def get_file_category(file_path: Path) -> str:
    extension = file_path.suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


def build_preview(folder_path: str) -> dict:
    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError("The specified folder does not exist.")

    if not folder.is_dir():
        raise NotADirectoryError("The specified path is not a directory.")

    files = []

    for item in folder.iterdir():
        if item.is_symlink():
            continue

        if not item.is_file():
            continue

        files.append(
            {
                "name": item.name,
                "extension": item.suffix.lower(),
                "category": get_file_category(item),
            }
        )

    return {
        "folder_path": str(folder),
        "total_files": len(files),
        "files": files,
    }
