from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from database import Base


class CalendarSort(Base):
    __tablename__ = "calendar_sorts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    date_key = Column(String(10), nullable=False)          # YYYY-MM-DD
    ordered_keys = Column(Text, nullable=False, default="[]")  # JSON ["db:1","gcal:xxx"]
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
