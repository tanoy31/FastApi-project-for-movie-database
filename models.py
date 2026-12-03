from database import Base
from sqlalchemy import Column,Integer ,String,Boolean,ForeignKey,Float

class Movie(Base):
    __tablename__='movie'
    movie_id=Column(Integer,primary_key=True)
    title=Column(String)
    director=Column(String)
    genre=Column(String)
    duration=Column(Integer)
    rating=Column(Float)

