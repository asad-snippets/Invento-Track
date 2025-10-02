from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Product(Base):
    __tablename__ = "product"

    id = Column(Integer, primary_key=True, index=True,autoincrement=True)
    name = Column(String(255), nullable=False)          # ✅ VARCHAR(255)
    description = Column(String(500))                   # ✅ VARCHAR(500)
    price = Column(Float, nullable=False)               # ✅ price should not be NULL
    quantity = Column(Integer, nullable=False, default=1)  # ✅ default 0
