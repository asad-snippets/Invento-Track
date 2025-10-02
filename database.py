from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
db_url="mysql://root:asad1234@localhost:3306/products"
engine=create_engine(db_url)
session=sessionmaker(autocommit=False,autoflush=False,bind=engine)