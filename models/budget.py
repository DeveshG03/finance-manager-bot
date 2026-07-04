from sqlalchemy import Column, Integer, String, Float
from database import Base


class Budget(Base):
    __tablename__ = "budgets"

    id = Column(Integer, primary_key=True)

    telegram_id = Column(String)

    category = Column(String)

    monthly_limit = Column(Float)