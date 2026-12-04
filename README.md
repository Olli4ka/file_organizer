# File Organizer
File Organizer is a local web application designed to simplify file management. It scans a selected folder, identifies files by their extensions, and organizes them into automatically created category folders.

Before moving anything, users can preview the organization plan and review the files that will be moved or skipped.

---



![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.165.0-009688?logo=fastapi&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-2.14.4-E92063?logo=pydantic&logoColor=white)
![Uvicorn](https://img.shields.io/badge/Uvicorn-ASGI-4051B5?logo=gunicorn&logoColor=white)

![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6%2B-F7DF1E?logo=javascript&logoColor=black)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3.8-7952B3?logo=bootstrap&logoColor=white)

![pytest](https://img.shields.io/badge/pytest-9.2.0-0A9EDC?logo=pytest&logoColor=white)
![Coverage](https://img.shields.io/badge/Coverage-91%25-brightgreen)
![Black](https://img.shields.io/badge/Code%20Style-Black-000000)
![isort](https://img.shields.io/badge/Imports-isort-1674B1)
![ESLint](https://img.shields.io/badge/ESLint-Enabled-4B32C3?logo=eslint&logoColor=white)

[![CI](https://github.com/Olli4ka/file_organizer/actions/workflows/ci.yml/badge.svg)](https://github.com/Olli4ka/file_organizer/actions/workflows/ci.yml)

---

## Features

- **Folder preview** — inspect files and their target categories before making changes.
- **File organization** — move files into automatically created category folders.
- **Confirmation before execution** — review the preview before organizing files.
- **File categorization** — classify files by their extensions.
- **Collision handling** — skip files when a file with the same name already exists in the destination.
- **Symbolic link handling** — skip symbolic links.
- **Error reporting** — display moved, skipped, and failed files.
- **Non-recursive processing** — organize files in the selected folder without processing nested directories.

## Supported File Categories

| Category | Extensions |
|---|---|
| Images | `.jpg`, `.jpeg`, `.png`, `.gif`, `.svg` |
| Documents | `.pdf`, `.docx`, `.txt`, `.xlsx`, `.pptx` |
| Archives | `.zip`, `.rar`, `.7z`, `.tar` |
| Music | `.mp3`, `.wav`, `.flac` |
| Scripts | `.py`, `.js`, `.html` |
| Others | All unsupported extensions and files without an extension |

---

## Project Structure

```text
file_organizer/
├── app/
│   ├── __init__.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py                                     # API endpoints for preview and file organization
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py                                     # Application settings and configuration
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── preview.py                                    # Pydantic schema for preview requests
│   │   └── organize.py                                   # Pydantic schema for organization requests
│   ├── services/
│   │   ├── __init__.py
│   │   ├── preview.py                                    # File scanning and preview generation logic
│   │   └── organize.py                                   # File organization and operation reporting logic
│   └── main.py                                           # FastAPI application initialization and configuration
├── static/
│   ├── css/
│   │   └── style.css                                     # Custom application styles
│   ├── img/                                              # Application images and visual assets
│   └── js/
│       └── main.js                                       # Frontend logic and API interactions
├── templates/
│   └── index.html                                        # Main application page
├── tests/
│   ├── __init__.py
│   ├── test_api.py                                       # API endpoint tests
│   ├── test_preview.py                                   # File preview service tests
│   └── test_organize.py                                  # File organization service tests
├── .github/
│   └── workflows/
│       └── ci.yml                                        # GitHub Actions CI workflow
├── eslint.config.js                                      # ESLint configuration
├── package.json                                          # Node.js dependencies and npm scripts
├── package-lock.json                                     # Locked npm dependency versions
├── requirements.txt                                      # Python application dependencies
├── requirements-dev.txt                                  # Python development and testing dependencies
├── .gitignore                                            # Files and directories excluded from Git
└── README.md                                             # Project documentation
```

---

## Getting Started

### Prerequisites

- Python 3.12+
- Git
- Node.js (for JavaScript code quality checks)

### Installation

1. Clone the repository:

```bash
git clone https://github.com/Olli4ka/file_organizer.git
cd file_organizer
```

2. Create and activate a virtual environment:

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install application dependencies:

```bash
python -m pip install -r requirements.txt
```

### Running the Application

Start the development server:

```bash
python -m uvicorn app.main:app --reload
```

Open the application in your browser:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

---

## Running Tests

Install development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Run the test suite with coverage:

```bash
python -m pytest --cov=app --cov-report=term-missing
```

---

## JavaScript Code Quality

Install Node.js dependencies:

```bash
npm ci
```

Run ESLint:

```bash
npm run lint:js
```

---

## Continuous Integration

GitHub Actions automatically runs the CI workflow on pushes and pull requests targeting the `main` branch.

The workflow runs on an Ubuntu GitHub-hosted runner and checks:

- Python code formatting with Black.
- Import sorting with isort.
- Automated tests with pytest and coverage.
- JavaScript code quality with ESLint.

---

## Future Improvements

The following features are planned for future versions:

- **Custom Categories** — allow users to create and manage their own file categories.
- **Custom File Extensions** — let users configure which extensions belong to each category.
- **Advanced Sorting Rules** — support additional sorting criteria and organization strategies.
- **Sorting History** — keep a record of previous organization operations.
- **Undo Last Operation** — restore files to their original locations.
- **Advanced Statistics** — provide detailed summaries and statistics about organized files.
- **Enhanced Logging** — introduce more detailed application logs.
- **Performance Improvements** — optimize file processing and improve overall application performance.

---

## License

This project was created for educational and portfolio purposes.