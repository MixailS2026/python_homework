from sqlalchemy import Column, Integer, String
from database import Base


class Subject(Base):
    __tablename__ = "subject"

    subject_id = Column(Integer, primary_key=True, autoincrement=True)
    subject_title = Column(String, nullable=False)
