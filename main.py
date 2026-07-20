from fastapi import Depends, FastAPI,HTTPException
from sqlalchemy.orm import Session

from DB import SessionLocal,Base,ENGINE
from model import todo_list as Todo
from schema import TodoCreate as Todo_Create, TodoUpdate as Todo_Update

Base.metadata.create_all(bind=ENGINE)
app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#POSTING THE VALUES IN TODO_LIST TABLE(POST METHOD)
@app.post("/todos", response_model=Todo_Create)
def create_todo(todo: Todo_Create, db: Session = Depends(get_db)):
    db_todo = Todo(**todo.dict())
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo


#GETTING THE FULL RECORDS FROM TODO_LIST TABLE(GET METHOD)
@app.get("/todos", response_model=list[Todo_Create])
def respose_todos(db: Session = Depends(get_db)):
    return db.query(Todo).all()



#GETTING THE SINGLE RECORD FROM TODO_LIST TABLE(GET METHOD)
@app.get("/todos/{todo_id}",response_model=Todo_Create)
def Single_response_todo(todo_id:int, db: Session = Depends(get_db)):
    db_todo = db.query(Todo).filter(Todo.ID == todo_id).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return db_todo



#UPDATING THE SINGLE RECORD FROM TODO_LIST TABLE(PUT METHOD)
@app.put("/todos/{todo_id}", response_model=Todo_Update)
def update_todo(todo_id: int, todo: Todo_Create, db: Session = Depends(get_db)):
    db_todo = db.query(Todo).filter(Todo.ID == todo_id).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    for key, value in todo.dict().items():
        setattr(db_todo, key, value)
    db.commit()
    db.refresh(db_todo)
    return db_todo

#DELETING THE SINGLE RECORD FROM TODO_LIST TABLE(DELETE METHOD)
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int, db : Session = Depends(get_db)):
    db_todo = db.query(Todo).filter(Todo.ID == todo_id).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    db.delete(db_todo)
    db.commit()
    return({"message": f"todo with ID {todo_id} has been deleted successfully."})