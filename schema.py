from pydantic import BaseModel


class TodoBase(BaseModel):
    TITLE: str
    DESCRIPTION: str | None = None
    COMPLETED: bool = False


class TodoCreate(TodoBase):
    pass


class TodoUpdate(TodoBase):
    ID: int

    class Config:
        orm_mode = True