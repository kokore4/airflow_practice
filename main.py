import datetime as datetime
from sqlalchemy import Column, Integer, VARCHAR, create_engine, Date, Boolean, Float, TIMESTAMP
from sqlalchemy.orm import sessionmaker

from model.base import Base
from model.currency import Currency
from config import SQLALCHEMY_DATABASE_URL
from model.weather import OpenWeather
from model.weather_base import Weather


engine = create_engine(SQLALCHEMY_DATABASE_URL)

Base.metadata.create_all(bind=engine)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
session_local = SessionLocal()


obj = OpenWeather('16b777f95827c77f98c67c73a67aad0e')
result = obj.get_current_weather(city='Moscow')

new_record = Weather (
    city=result["Город"],
    country=result["Страна"],
    temperature=result["Температура"],
    feeling=result["Город"],
    date_save=datetime.datetime.now()
)

session_local.add(new_record)

session_local.commit()