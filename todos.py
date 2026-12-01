# 一个内存版的待办事项应用程序
# todos = []

# while True:
#     command = input("请输入命令（add/list/done/quit）：")

#     if command.startswith("add "):
#         task = command[4:]
#         todos.append([task, False])
#         print(f"已添加：{task}")

#     elif command == "list":
#         if len(todos) == 0:
#             print("还没有任务")
#         else:
#             for i, item in enumerate(todos):
#                 status = "✓" if item[1] else " "
#                 print(f"{i + 1}. [{status}] {item[0]}")

#     elif command.startswith("done "):

#         try:
#             num = int(command[5:]) - 1
#         except ValueError:
#             print("请输入有效的编号")
#             continue

#         if 0 <= num < len(todos):
#             todos[num][1] = True
#             print(f"已完成：{todos[num][0]}")
#         else:
#             print("没有这个编号")

#     elif command == "quit":
#         break

#     else:
#         print("不认识这个命令")

import json
import os

FILE = "todos.json"

def load_todos():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_todos(todos):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)

def show_todos(todos):
    if len(todos) == 0:
        print("还没有任务")
        return
    for i, item in enumerate(todos):
        status = "✓" if item[1] else " "
        print(f"{i + 1}. [{status}] {item[0]}")


def add_todo(todos, task):
    todos.append([task, False])
    print(f"已添加：{task}")


def done_todo(todos, num):
    if 0 <= num < len(todos):
        todos[num][1] = True
        print(f"已完成：{todos[num][0]}")
    else:
        print("没有这个编号")


def main():
    todos = load_todos()
    while True:
        command = input("请输入命令（add/list/done/quit）：")

        if command.startswith("add "):
            task = command[4:].strip()
            if task == "":
                print("任务不能为空")
                continue
            add_todo(todos, task)
            save_todos(todos)

        elif command == "list":
            show_todos(todos)

        elif command.startswith("done "):
            try:
                num = int(command[5:]) - 1
            except ValueError:
                print("done 后面要跟数字")
                continue
            done_todo(todos, num)
            save_todos(todos)

        elif command == "quit":
            break

        else:
            print("不认识这个命令")


if __name__ == "__main__":
    main()