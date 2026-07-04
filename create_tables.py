from database import engine

from models.user import User
from models.transaction import Transaction
from models.budget import Budget
from database import Base

Base.metadata.create_all(bind=engine)

print("Tables Created")