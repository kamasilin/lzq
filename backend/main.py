from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["null", "http://localhost:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

todos = [
    {"id": 1, "text": "买牛奶", "done": False},
    {"id": 2, "text": "写代码", "done": True},
    {"id": 3, "text": "学 FastAPI", "done": False},
]


@app.get("/")
def root():
    return {"message": "后端跑起来了"}


@app.get("/todos")
def get_todos():
    return todos