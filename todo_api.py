from fastapi import FastAPI, Path
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

todos = {
    1: {
        "title": "Learn FastAPI",
        "description": "Complete the basics of FastAPI",
        "done": False
    }
}


class Todo(BaseModel):
    title: str
    description: str
    done: bool


class UpdateTodo(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    done: Optional[bool] = None


@app.get("/")
def index():
    return {"message": "Welcome to my Todo API"}


@app.get("/get-todo/{todo_id}")
def get_todo(todo_id: int = Path(..., description="The ID of the todo you want to view")):
    return todos[todo_id]


@app.get("/get-all-todos")
def get_all_todos():
    return todos


@app.post("/create-todo/{todo_id}")
def create_todo(todo_id: int, todo: Todo):
    if todo_id in todos:
        return {"Error": "Todo already exists"}
    todos[todo_id] = todo.model_dump()
    return todos[todo_id]


@app.put("/update-todo/{todo_id}")
def update_todo(todo_id: int, todo: UpdateTodo):
    if todo_id not in todos:
        return {"Error": "Todo does not exist"}

    if todo.title is not None:
        todos[todo_id]["title"] = todo.title

    if todo.description is not None:
        todos[todo_id]["description"] = todo.description

    if todo.done is not None:
        todos[todo_id]["done"] = todo.done

    return todos[todo_id]


@app.delete("/delete-todo/{todo_id}")
def delete_todo(todo_id: int):
    if todo_id not in todos:
        return {"Error": "Todo does not exist"}
    del todos[todo_id]
    return {"Message": "Todo deleted successfully"}

@app.get("/todos-count")
def get_todos_count():
    return {"total_todos": len(todos)}