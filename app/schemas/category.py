
from pydantic import BaseModel, ConfigDict, Field


class Category_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str = Field(min_length=1)
    description: str | None = None

class Category_Create_Schema(BaseModel):
    title: str = Field(min_length=1)
    description: str | None = None



class Category_Update_Schema(BaseModel):
    title: str | None = None
    description: str | None = None

