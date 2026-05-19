from sqlalchemy import Column, Integer, String, Boolean, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from database import Base


class TodoItem(Base):
    __tablename__ = "todo_items"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)

    # 공통
    type = Column(String(20), nullable=False)   # todo | event | journal | trip
    date_key = Column(String(10), nullable=False, index=True)  # YYYY-MM-DD
    done = Column(Boolean, default=False)
    sort_order = Column(Integer, default=0)

    # todo
    text = Column(String(500), nullable=True)

    # event
    title = Column(String(200), nullable=True)
    event_month = Column(String(10), nullable=True)
    event_day = Column(String(10), nullable=True)
    event_start_time = Column(String(5), nullable=True)   # HH:MM
    event_end_time = Column(String(5), nullable=True)     # HH:MM
    event_location = Column(String(200), nullable=True)
    event_memo = Column(Text, nullable=True)
    event_url = Column(String(500), nullable=True)
    event_color = Column(String(20), nullable=True)

    # journal
    journal_content = Column(Text, nullable=True)

    # trip
    trip_city = Column(String(100), nullable=True)
    trip_country = Column(String(100), nullable=True)
    trip_start_key = Column(String(10), nullable=True)
    trip_end_key = Column(String(10), nullable=True)
    trip_start_text = Column(String(50), nullable=True)
    trip_end_text = Column(String(50), nullable=True)
    trip_image_url = Column(String(500), nullable=True)

    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
