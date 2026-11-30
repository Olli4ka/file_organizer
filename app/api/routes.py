from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from app.core.config import TEMPLATES_DIR
from app.schemas.organize import OrganizeRequest
from app.schemas.preview import PreviewRequest
from app.services.organize import organize_folder
from app.services.preview import build_preview

router = APIRouter()


@router.get("/")
async def root():
    return FileResponse(TEMPLATES_DIR / "index.html")


@router.post("/api/preview")
async def preview_folder(request: PreviewRequest):
    try:
        return build_preview(request.folder_path)

    except FileNotFoundError:
        raise HTTPException(
            status_code=404,
            detail="The specified folder does not exist.",
        )

    except NotADirectoryError:
        raise HTTPException(
            status_code=400,
            detail="The specified path is not a directory.",
        )

    except PermissionError:
        raise HTTPException(
            status_code=403,
            detail="Permission denied when accessing the folder.",
        )


@router.post("/api/organize")
async def organize(request: OrganizeRequest):
    try:
        return organize_folder(request.folder_path)

    except FileNotFoundError:
        raise HTTPException(
            status_code=404,
            detail="The specified folder does not exist.",
        )

    except NotADirectoryError:
        raise HTTPException(
            status_code=400,
            detail="The specified path is not a directory.",
        )

    except PermissionError:
        raise HTTPException(
            status_code=403,
            detail="Permission denied when accessing the folder.",
        )
