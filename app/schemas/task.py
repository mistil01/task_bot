from pydantic import BaseModel, ConfigDict


class Task_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str
    completed: bool

class Task_Create_Schema(BaseModel):
    title: str



class Task_Update_Schema(BaseModel):
    title: str | None = None
    completed: bool | None = None