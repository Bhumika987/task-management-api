from sqlalchemy import Integer, String, BOOLEAN, Column, ForeignKey
from src.utils.db import Base

class TaskModel(Base):
    __tablename__ = "user_tasks"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(String)
    is_completed = Column(BOOLEAN, default=False)

    user_id = Column(Integer, ForeignKey("user_table.id", ondelete="CASCADE"))
