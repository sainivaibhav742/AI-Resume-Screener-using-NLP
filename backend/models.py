from sqlalchemy import Column, Integer, String, Float, Text
from database import Base

class ScreeningResult(Base):
    __tablename__ = "screening_results"

    id = Column(Integer, primary_key=True, index=True)
    file_name = Column(String, index=True)
    score = Column(Float)
    status = Column(String)
    matched_keywords = Column(Text)  # Storing as a comma-separated string
    preview = Column(Text)
