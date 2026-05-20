from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import models, schemas, deps

router = APIRouter(prefix="/tasks")

@router.post("")
def create_task(task: schemas.TaskCreate, db: Session = Depends(deps.get_db), user=Depends(deps.get_current_user)):
    new_task = models.Task(title=task.title, owner_id=user.id)
    db.add(new_task)
    db.commit()
    return new_task

@router.get("")
def get_tasks(completed: bool = None, skip: int = 0, limit: int = 5,
              db: Session = Depends(deps.get_db), user=Depends(deps.get_current_user)):
    query = db.query(models.Task).filter_by(owner_id=user.id)
    if completed is not None:
        query = query.filter_by(completed=completed)
    return query.offset(skip).limit(limit).all()

@router.put("/{task_id}")
def complete_task(task_id: int, db: Session = Depends(deps.get_db), user=Depends(deps.get_current_user)):
    task = db.query(models.Task).filter_by(id=task_id, owner_id=user.id).first()
    task.completed = True
    db.commit()
    return task

@router.delete("/{task_id}")
def delete_task(task_id: int, db: Session = Depends(deps.get_db), user=Depends(deps.get_current_user)):
    task = db.query(models.Task).filter_by(id=task_id, owner_id=user.id).first()
    db.delete(task)
    db.commit()
    return {"msg": "Deleted"}