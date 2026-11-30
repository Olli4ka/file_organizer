from pydantic import BaseModel, Field


class PreviewRequest(BaseModel):
    folder_path: str = Field(min_length=1)
