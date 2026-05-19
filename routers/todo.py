import json
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from database import get_db
from models.user import User
from models.todo import TodoItem
from models.calendar_sort import CalendarSort
from schemas.todo import TodoItemCreate, TodoItemUpdate, TodoItemResponse, ReorderRequest, CalendarSortSave, CalendarSortResponse
from utils.auth import get_current_user

router = APIRouter()


@router.get("/items", response_model=List[TodoItemResponse])
def get_items(
    date: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = db.query(TodoItem).filter(TodoItem.user_id == current_user.id)

    if date:
        # trip은 기간으로 필터 (start_key <= date <= end_key)
        from sqlalchemy import or_, and_
        query = query.filter(
            or_(
                and_(TodoItem.type != "trip", TodoItem.date_key == date),
                and_(
                    TodoItem.type == "trip",
                    TodoItem.trip_start_key <= date,
                    TodoItem.trip_end_key >= date,
                ),
            )
        )

    return query.order_by(TodoItem.sort_order, TodoItem.id).all()


@router.post("/items", response_model=TodoItemResponse, status_code=201)
def create_item(
    body: TodoItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    item = TodoItem(user_id=current_user.id, **body.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.patch("/items/{item_id}", response_model=TodoItemResponse)
def update_item(
    item_id: int,
    body: TodoItemUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    item = db.query(TodoItem).filter(
        TodoItem.id == item_id, TodoItem.user_id == current_user.id
    ).first()
    if not item:
        raise HTTPException(status_code=404, detail="항목을 찾을 수 없습니다.")

    for field, value in body.model_dump(exclude_unset=True).items():
        setattr(item, field, value)

    db.commit()
    db.refresh(item)
    return item


@router.delete("/items/{item_id}", status_code=204)
def delete_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    item = db.query(TodoItem).filter(
        TodoItem.id == item_id, TodoItem.user_id == current_user.id
    ).first()
    if not item:
        raise HTTPException(status_code=404, detail="항목을 찾을 수 없습니다.")

    db.delete(item)
    db.commit()


@router.patch("/items/reorder", status_code=200)
def reorder_items(
    body: ReorderRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    for order, item_id in enumerate(body.ordered_ids):
        db.query(TodoItem).filter(
            TodoItem.id == item_id, TodoItem.user_id == current_user.id
        ).update({"sort_order": order})
    db.commit()
    return {"ok": True}


@router.get("/trips", response_model=List[TodoItemResponse])
def get_trips(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return (
        db.query(TodoItem)
        .filter(TodoItem.user_id == current_user.id, TodoItem.type == "trip")
        .order_by(TodoItem.trip_start_key)
        .all()
    )


@router.get("/journals", response_model=List[TodoItemResponse])
def get_journals(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return (
        db.query(TodoItem)
        .filter(TodoItem.user_id == current_user.id, TodoItem.type == "journal")
        .order_by(TodoItem.date_key.desc())
        .all()
    )


@router.get("/calendar-sort", response_model=CalendarSortResponse)
def get_calendar_sort(
    date: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    row = db.query(CalendarSort).filter(
        CalendarSort.user_id == current_user.id,
        CalendarSort.date_key == date,
    ).first()
    if not row:
        return CalendarSortResponse(date_key=date, ordered_keys=[])
    return CalendarSortResponse(date_key=date, ordered_keys=json.loads(row.ordered_keys))


@router.post("/calendar-sort", status_code=200)
def save_calendar_sort(
    body: CalendarSortSave,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    row = db.query(CalendarSort).filter(
        CalendarSort.user_id == current_user.id,
        CalendarSort.date_key == body.date_key,
    ).first()
    if row:
        row.ordered_keys = json.dumps(body.ordered_keys)
    else:
        row = CalendarSort(
            user_id=current_user.id,
            date_key=body.date_key,
            ordered_keys=json.dumps(body.ordered_keys),
        )
        db.add(row)
    db.commit()
    return {"ok": True}
