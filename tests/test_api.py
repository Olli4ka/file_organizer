from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "File Organizer" in response.text
    assert "Your files, organized automatically." in response.text


def test_openapi_schema():
    response = client.get("/openapi.json")

    assert response.status_code == 200

    schema = response.json()

    assert schema["info"]["title"] == "File Organizer"
    assert schema["info"]["version"] == "1.0.0"
    assert "/" in schema["paths"]
    assert "get" in schema["paths"]["/"]


def test_static_css():
    response = client.get("/static/css/style.css")

    assert response.status_code == 200
    assert "text/css" in response.headers["content-type"]
    assert "background-color" in response.text


def test_preview_endpoint(tmp_path):
    (tmp_path / "photo.jpg").write_text("image")
    (tmp_path / "report.pdf").write_text("document")

    response = client.post(
        "/api/preview",
        json={"folder_path": str(tmp_path)},
    )

    assert response.status_code == 200

    result = response.json()

    assert result["folder_path"] == str(tmp_path)
    assert result["total_files"] == 2

    files = {item["name"]: item for item in result["files"]}

    assert files["photo.jpg"]["category"] == "Images"
    assert files["report.pdf"]["category"] == "Documents"


def test_preview_endpoint_nonexistent_folder(tmp_path):
    folder = tmp_path / "nonexistent"

    response = client.post(
        "/api/preview",
        json={"folder_path": str(folder)},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "The specified folder does not exist."


def test_preview_endpoint_file_instead_of_folder(tmp_path):
    file_path = tmp_path / "document.txt"
    file_path.write_text("test")

    response = client.post(
        "/api/preview",
        json={"folder_path": str(file_path)},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "The specified path is not a directory."


def test_preview_endpoint_empty_folder_path():
    response = client.post(
        "/api/preview",
        json={"folder_path": ""},
    )

    assert response.status_code == 422


def test_organize_endpoint(tmp_path):
    (tmp_path / "photo.jpg").write_text("image")
    (tmp_path / "report.pdf").write_text("document")

    response = client.post(
        "/api/organize",
        json={"folder_path": str(tmp_path)},
    )

    assert response.status_code == 200

    result = response.json()

    assert result["folder_path"] == str(tmp_path)
    assert len(result["moved"]) == 2
    assert len(result["skipped"]) == 0
    assert len(result["errors"]) == 0

    assert (tmp_path / "Images" / "photo.jpg").exists()
    assert (tmp_path / "Documents" / "report.pdf").exists()


def test_organize_endpoint_skips_existing_files(tmp_path):
    (tmp_path / "photo.jpg").write_text("new image")

    images_folder = tmp_path / "Images"
    images_folder.mkdir()

    existing_file = images_folder / "photo.jpg"
    existing_file.write_text("existing image")

    response = client.post(
        "/api/organize",
        json={"folder_path": str(tmp_path)},
    )

    assert response.status_code == 200

    result = response.json()

    assert len(result["moved"]) == 0
    assert len(result["skipped"]) == 1
    assert len(result["errors"]) == 0

    assert (tmp_path / "photo.jpg").read_text() == "new image"
    assert existing_file.read_text() == "existing image"


def test_organize_endpoint_nonexistent_folder(tmp_path):
    folder = tmp_path / "nonexistent"

    response = client.post(
        "/api/organize",
        json={"folder_path": str(folder)},
    )

    assert response.status_code == 404


def test_organize_endpoint_file_instead_of_folder(tmp_path):
    file_path = tmp_path / "document.txt"
    file_path.write_text("test")

    response = client.post(
        "/api/organize",
        json={"folder_path": str(file_path)},
    )

    assert response.status_code == 400
