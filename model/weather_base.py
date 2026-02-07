from sqlalchemy import Column, Integer, VARCHAR, create_engine, Date, Boolean, Float, TIMESTAMP
from model.base import Base

class Weather(Base):
    __tablename__ = 'weather'
    id = Column(Integer, nullable=False, unique=True, primary_key=True, autoincrement=True)
    city = Column(VARCHAR(1000), nullable=False)
    country = Column(VARCHAR(50), nullable=True)
    temperature = Column(Float, nullable=True)
    feeling = Column(VARCHAR(50), nullable=True)
    date_save = Column(TIMESTAMP, nullable=True)


