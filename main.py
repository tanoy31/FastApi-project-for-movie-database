from fastapi import FastAPI,Depends,HTTPException,Query
from sqlalchemy.orm import Session
import models
from database import engine,SessionLocal
from typing import Annotated, Optional, Literal
from models import Movie
from pydantic import BaseModel,Field
from fastapi.responses import JSONResponse


app=FastAPI()
models.Base.metadata.create_all(bind=engine)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

class Movie_Create(BaseModel):
    movie_id:int=Field(gt=0)
    title:str=Field(max_length=100)
    director:str=Field(max_length=100)
    genre: Literal["action","comedy","drama","thriller"]
    duration:int=Field(gt=0)
    rating:float=Field(gt=0,lt=6)

class Movie_Update(BaseModel):
    title:Optional[str]=Field(default=None)
    director:Optional[str]=Field(max_length=100,default=None)
    genre: Optional[Literal["action", "comedy", "drama", "thriller"]]=Field(default=None)
    duration:Optional[int]=Field(gt=0,default=None)
    rating:Optional[float]=Field(default=None,gt=0,lt=6)

db_dependency=Annotated[Session,Depends(get_db)]
@app.get("/movies")
def get_data(db:db_dependency):
    return db.query(Movie).all()

@app.get("/movies/{movie_id}")
def get_single_data(db:db_dependency,movie_id:int):
    specific_result= db.query(Movie).filter(Movie.movie_id==movie_id).first()
    if(specific_result is not None):
        return specific_result
    else:
        raise HTTPException(status_code=404,detail="Movie not found in database")

@app.post("/create_movies")
def get_data(db:db_dependency,new_movie:Movie_Create):
    check=db.query(Movie).filter(Movie.movie_id==new_movie.movie_id).first()
    if check is not None:
        raise HTTPException(status_code=400,detail="Movie with this ID already exist")
    movie_model=Movie(**new_movie.model_dump())
    db.add(movie_model)
    db.commit()
    return JSONResponse(status_code=201,content="Movie created successfully")

@app.put("/update/{movie_id}")
def update_data(db:db_dependency,movie_id:int,update_movie:Movie_Update):
    check=db.query(Movie).filter(Movie.movie_id==movie_id).first()
    if check is None:
        raise HTTPException(status_code=404,detail="Id not found in database")
    update_data=update_movie.model_dump(exclude_unset=True)

    for key,value in update_data.items():
        setattr(check,key,value)
    db.commit()
    return JSONResponse(status_code=201,content="Movie updated successfully")

@app.delete('/delete/{movie_id}')
def delete(db:db_dependency, movie_id:int):
    check=db.query(Movie).filter(Movie.movie_id==movie_id).first()
    if check is None:
        raise HTTPException(status_code=404,detail="Id not found in database")

    db.query(Movie).filter(Movie.movie_id==movie_id).delete()
    db.commit()
    return JSONResponse(status_code=201,content="Movie deleted successfully") 
  
