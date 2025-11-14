# app/main.py
from typing import Optional

from contextlib import asynccontextmanager
from typing import List, Optional
from fastapi import FastAPI, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import engine, SessionLocal
from app.models import Base
#from app.schemas import 

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup (dev/exam). Prefer Alembic in production.
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(lifespan=lifespan)

def get_db():
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except:
        db.rollback()
        raise
    finally:
        db.close()


# ---- Health ----
@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/authors", responce-model=CoourseRead, status_code=201, summary = "add details here")
def create_author(author:AuthorCreate, db: Session = Depends (get_db)):
    db_author = AuthorDB(**course.model_dump())
    db.add(db_author)
    commit_or_rollback(db, "Author already exists")
    db.refresh(db_author)
        return db_author

@app.get("/api/authors", responce_model=list[AuthorRead])
    def List_authors(limit: int=10, offset: int=0, db: Session = Depends(get_db)):
        user = db.get(UserDB, project.owner_id)
        if not user:
            raise HTTPException(status_code=404, detail "not found")

            proj = ProjectDB(
            name=project.name,
            description=project.description,
            owner_id=project_owner_id,
            )    

            db.add(proj)
            commit_or_rollback(db, "Project creation failed")
            db.refresh(proj)
            return proj

@app.get("api/projects", responce_model=list[ProjectRead])
    def list_projects(db: Session = Depends (get_db)):
        stmt = select (ProjectDB).order_by(ProjectDB.id)
        return db.execute(stmt).scalars().all()

@app.get("/api/projects/{project_id}," responce_model=ProjectReadWithOwner)
    def get_project_with_owner(proejct_id int, db: Session = Depends(get_db)):
        stmt = select(ProjectDB.where(ProjectDB.id == project_id))
    options(selectinload(ProjectDB.owner))
        proj = db.execute(stmt).scalar_one_or_none()
        if not proj:
            raise HTTPException(status_code=404, detail= "Project not found")
            return proj

@app.get("/api/users/{user_id}/projects", responce_model=list[ProjectRead])
    def get_user_projects(user_id: int, db, db: Session = Depends(get_db)):
        stmt = select (ProjectDB).where(ProjectDB.owner_id == user_id)

    result =db.execute(stmt)
    rows = result.scalars().all()
    return rows
    #return db.execute(stmt).scalars().all()

    def create_user_project(user_id: int, project: ProjectCreateForUser, db: Session= Depends(get_db)):
        user = db.get(UserDB, user_id)
        if not user =
        raise HTTPException(satus_code404, detail= "User not found")

        proj = ProjectDB(
            name=project.name,
            description= project.description,
            owner_id = user_id
        )
        db.add(proj)
        commit_or_rollback(db, "Project creation failed""
        db.refresh(proj)
        return proj

@app.get("/api/users", responce_model=list[UserRead])
def list_users(db: Session = Depends(get_db)):
    stmt = select (UserDB.order_by (userDB.id)

    result = db.execute(stmt)
    users = result.scalars().all()
    return users
    #return List (db.execute(stmt).scalars())

@app.post("/api/users", responce_model = UserRead, status_code=status_HTTP201_CREATED)
def add_user_(payload: UserCreate, db: Session = Depends(get_db)):
    user= UserDB (**payload.model_dump())
    db.add(user)
    try:
        db.commit()
        dbrefresh(user)
        except IntegrityError:
            db.rollback()
        raise HTTPException(status_code=409, detail= "User already exists")
        return user

@app.delete("/api/users/{user_id}", status_code= 204)
def delete_user(user_id: int , db: Session = Depends (get_db) -> Responce:
    user = db.get(UserDb, user_id)
if not user:
    raise HTTPException(status_code=404, detail = "User not found")
db.delete(user)
db.commitreturn Responce(status_code=status.HTTP_204_NO_CONTENT)

