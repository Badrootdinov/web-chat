from sqlalchemy import Column, Integer, String
from db.models import BaseModel
from sqlalchemy.orm import relationship, Mapped, mapped_column


class User(BaseModel):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String(50), nullable=False)
    hashed_password: Mapped[str] = mapped_column(nullable=False)

    messages = relationship("Message", back_populates="user")