from sqlalchemy import Boolean, Column, Integer, String
from DB import Base


class todo_list(Base):
    __tablename__ = "TODO_LIST"

    ID = Column(Integer, primary_key=True, index=True)
    TITLE = Column(String(100), nullable=False)
    DESCRIPTION = Column(String(100), nullable=False)
    COMPLETED = Column(Boolean, default=False)