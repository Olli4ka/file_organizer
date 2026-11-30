import shutil
from pathlib import Path

from app.services.preview import get_file_category


def organize_folder(folder_path: str) -> dict:
    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError("The specified folder does not exist.")

    if not folder.is_dir():
        raise NotADirectoryError("The specified path is not a directory.")

    report = {
        "folder_path": str(folder),
        "moved": [],
        "skipped": [],
        "errors": [],
    }

    for item in list(folder.iterdir()):
        try:
            if item.is_symlink():
                report["skipped"].append(
                    {
                        "name": item.name,
                        "reason": "Symbolic links are not supported.",
                    }
                )
                continue

            if not item.is_file():
                continue

            category = get_file_category(item)
            target_folder = folder / category
            target_file = target_folder / item.name

            if target_file.exists() or target_file.is_symlink():
                report["skipped"].append(
                    {
                        "name": item.name,
                        "reason": "A file with this name already exists.",
                    }
                )
                continue

            target_folder.mkdir(exist_ok=True)

            shutil.move(str(item), str(target_file))

            report["moved"].append(
                {
                    "name": item.name,
                    "category": category,
                }
            )

        except Exception as error:
            report["errors"].append(
                {
                    "name": item.name,
                    "reason": str(error),
                }
            )

    return report
