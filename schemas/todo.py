from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class TodoItemCreate(BaseModel):
    type: str           # todo | event | journal | trip
    date_key: str       # YYYY-MM-DD
    done: bool = False
    sort_order: int = 0

    # todo
    text: Optional[str] = None

    # event
    title: Optional[str] = None
    event_month: Optional[str] = None
    event_day: Optional[str] = None
    event_start_time: Optional[str] = None
    event_end_time: Optional[str] = None
    event_location: Optional[str] = None
    event_memo: Optional[str] = None
    event_url: Optional[str] = None
    event_color: Optional[str] = None

    # journal
    journal_content: Optional[str] = None

    # trip
    trip_city: Optional[str] = None
    trip_country: Optional[str] = None
    trip_start_key: Optional[str] = None
    trip_end_key: Optional[str] = None
    trip_start_text: Optional[str] = None
    trip_end_text: Optional[str] = None
    trip_image_url: Optional[str] = None


class TodoItemUpdate(BaseModel):
    done: Optional[bool] = None
    sort_order: Optional[int] = None
    text: Optional[str] = None
    title: Optional[str] = None
    event_month: Optional[str] = None
    event_day: Optional[str] = None
    event_start_time: Optional[str] = None
    event_end_time: Optional[str] = None
    event_location: Optional[str] = None
    event_memo: Optional[str] = None
    event_url: Optional[str] = None
    event_color: Optional[str] = None
    journal_content: Optional[str] = None
    trip_city: Optional[str] = None
    trip_country: Optional[str] = None
    trip_start_key: Optional[str] = None
    trip_end_key: Optional[str] = None
    trip_start_text: Optional[str] = None
    trip_end_text: Optional[str] = None
    trip_image_url: Optional[str] = None


class TodoItemResponse(BaseModel):
    id: int
    type: str
    date_key: str
    done: bool
    sort_order: int
    text: Optional[str]
    title: Optional[str]
    event_month: Optional[str]
    event_day: Optional[str]
    event_start_time: Optional[str]
    event_end_time: Optional[str]
    event_location: Optional[str]
    event_memo: Optional[str]
    event_url: Optional[str]
    event_color: Optional[str]
    journal_content: Optional[str]
    trip_city: Optional[str]
    trip_country: Optional[str]
    trip_start_key: Optional[str]
    trip_end_key: Optional[str]
    trip_start_text: Optional[str]
    trip_end_text: Optional[str]
    trip_image_url: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class ReorderRequest(BaseModel):
    ordered_ids: List[int]


class CalendarSortSave(BaseModel):
    date_key: str
    ordered_keys: List[str]   # ["db:1", "gcal:xxx", "db:2"]


class CalendarSortResponse(BaseModel):
    date_key: str
    ordered_keys: List[str]
