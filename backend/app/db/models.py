from sqlalchemy import Column, Integer, Text
from pgvector.sqlalchemy import Vector

from app.db.database import Base


class ResumeChunk(Base):

    __tablename__ = "resume_chunks"


    id = Column(
        Integer,
        primary_key=True
    )


    resume_id = Column(
        Integer
    )


    content = Column(
        Text
    )


    embedding = Column(
        Vector(1536)
    )