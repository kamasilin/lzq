from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
import os


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["null", "http://localhost:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

FILE = "todos.json"

def load_todos():
    if not os.path.exists(FILE):
        # 如果文件不存在，就返回一个默认的初始列表
        return [
            {"id": 1, "text": "买牛奶", "done": False},
            {"id": 2, "text": "写代码", "done": True},
            {"id": 3, "text": "学 FastAPI", "done": False},
        ]
    with open(FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_todos():
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)

# 启动时，读取数据
todos = load_todos()

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):  
    global todos
    todos = [t for t in todos if t["id"] != todo_id]
    save_todos()  # 保存更新后的数据
    return {"message": f"任务 {todo_id} 已删除"}    

class TodoCreate(BaseModel):
    text: str

@app.post("/todos")
def create_todo(todo: TodoCreate):
    new_id = max([t["id"] for t in todos],default=0) + 1 
    new_todo = {"id": new_id, "text": todo.text, "done": False}
    todos.append(new_todo)  
    save_todos()  # 保存更新后的数据
    return new_todo 

@app.put("/todos/{todo_id}/toggle")
def toggle_todo(todo_id: int):
    for t in todos:
        if t["id"] == todo_id:
            t["done"] = not t["done"]  # 如果是 True 就变 False，反之亦然
            save_todos()  # 保存更新后的数据
            return t
    return {"error": "没找到这个任务"}

@app.get("/")
def root():
    return {"message": "后端跑起来了"}


@app.get("/todos")
def get_todos():
    return todos