from sqlalchemy import select
from sqlalchemy.orm import Session

from .classifier import classify
from .models import Review, User
from .schemas import ReviewInput, UserInput


def list_users(db: Session):
    return db.scalars(select(User).order_by(User.id)).all()


def list_reviews(db: Session):
    return db.scalars(select(Review).order_by(Review.id.desc())).all()


def save_user(db: Session, user: User, data: UserInput) -> User:
    user.username = data.username
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def save_review(db: Session, review: Review, data: ReviewInput) -> Review:
    review.user_id = data.user_id
    review.text = data.text
    review.sentiment = classify(data.text)
    db.add(review)
    db.commit()
    db.refresh(review)
    return review


def delete(db: Session, record: User | Review) -> None:
    db.delete(record)
    db.commit()
