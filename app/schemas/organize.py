from pydantic import BaseModel, Field


class OrganizeRequest(BaseModel):
    folder_path: str = Field(min_length=1)
