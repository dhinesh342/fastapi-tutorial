from fastapi import HTTPException,status
from sqlalchemy.orm import Session
from .. import models,schemas
from ..hashing import Hash


def create(request:schemas.User,db:Session):
    # existingUser=db.query(models.User).filter(models.User.email==request.email).first()
    # print(existingUser)
    # if existingUser:
    #     return "Existing user"
    new_user=models.User(name=request.name,email=request.email,password=Hash.bcrypt(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def get(id:int,db:Session):
    user=db.query(models.User).filter(models.User.id==id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"User with ID:{id} is not available")
    return user

def getAllUser(db:Session):
    user=db.query(models.User).all()
    return user