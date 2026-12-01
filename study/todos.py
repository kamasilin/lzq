# 一个内存版的待办事项应用程序
todos = []

while True:
    command = input("请输入命令（add/list/done/quit）：")

    if command.startswith("add "):
        task = command[4:]
        todos.append([task, False])
        print(f"已添加：{task}")

    elif command == "list":
        if len(todos) == 0:
            print("还没有任务")
        else:
            for i, item in enumerate(todos):
                status = "✓" if item[1] else " "
                print(f"{i + 1}. [{status}] {item[0]}")

    elif command.startswith("done "):

        try:
            num = int(command[5:]) - 1
        except ValueError:
            print("请输入有效的编号")
            continue

        if 0 <= num < len(todos):
            todos[num][1] = True
            print(f"已完成：{todos[num][0]}")
        else:
            print("没有这个编号")

    elif command == "quit":
        break

    else:
        print("不认识这个命令")