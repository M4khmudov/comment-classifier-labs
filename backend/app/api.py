from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response
from psycopg.errors import ForeignKeyViolation, UniqueViolation
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from . import crud
from .database import get_db
from .models import Review, User
from .schemas import ReviewInput, ReviewOutput, UserInput, UserOutput

router = APIRouter()
Database = Annotated[Session, Depends(get_db)]


def find_user(user_id: int, db: Database) -> User:
    user = db.get(User, user_id)
    if user is None:
        raise HTTPException(404, "Пользователь не найден")
    return user


def find_review(review_id: int, db: Database) -> Review:
    review = db.get(Review, review_id)
    if review is None:
        raise HTTPException(404, "Отзыв не найден")
    return review


def save_user(db: Session, user: User, data: UserInput) -> User:
    try:
        return crud.save_user(db, user, data)
    except IntegrityError as error:
        db.rollback()
        if isinstance(error.orig, UniqueViolation):
            raise HTTPException(409, "Это имя уже занято") from error
        raise


def save_review(db: Session, review: Review, data: ReviewInput) -> Review:
    find_user(data.user_id, db)
    try:
        return crud.save_review(db, review, data)
    except IntegrityError as error:
        db.rollback()
        if isinstance(error.orig, ForeignKeyViolation):
            raise HTTPException(404, "Пользователь не найден") from error
        raise


@router.get("/users", response_model=list[UserOutput])
def list_users(db: Database):
    return crud.list_users(db)


@router.post("/users", response_model=UserOutput, status_code=201)
def create_user(data: UserInput, db: Database):
    return save_user(db, User(), data)


@router.get("/users/{user_id}", response_model=UserOutput)
def get_user(user: Annotated[User, Depends(find_user)]):
    return user


@router.put("/users/{user_id}", response_model=UserOutput)
def update_user(data: UserInput, user: Annotated[User, Depends(find_user)], db: Database):
    return save_user(db, user, data)


@router.delete("/users/{user_id}", status_code=204)
def delete_user(user: Annotated[User, Depends(find_user)], db: Database):
    crud.delete(db, user)
    return Response(status_code=204)


@router.get("/reviews", response_model=list[ReviewOutput])
def list_reviews(db: Database):
    return crud.list_reviews(db)


@router.post("/reviews", response_model=ReviewOutput, status_code=201)
def create_review(data: ReviewInput, db: Database):
    return save_review(db, Review(), data)


@router.get("/reviews/{review_id}", response_model=ReviewOutput)
def get_review(review: Annotated[Review, Depends(find_review)]):
    return review


@router.put("/reviews/{review_id}", response_model=ReviewOutput)
def update_review(data: ReviewInput, review: Annotated[Review, Depends(find_review)], db: Database):
    return save_review(db, review, data)


@router.delete("/reviews/{review_id}", status_code=204)
def delete_review(review: Annotated[Review, Depends(find_review)], db: Database):
    crud.delete(db, review)
    return Response(status_code=204)
