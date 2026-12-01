import random

# 1. 电脑生成随机数
# 1.1 让用户自己定义猜数范围的最大值
try:
    max_num = int(input("请输入猜数范围的最大值："))
except ValueError:
    print("请重新运行程序并输入一个整数。")
    exit()

secret = random.randint(1, max_num)
count = 0
# 2. 循环让用户猜
#2.1 循环的次数限定为5次。
for x in range(5):
    # 3. 获取用户输入并转成整数
    try:
        guess = int(input(f"猜一个 1~{max_num} 的数："))
    except ValueError:
        print("请输入一个有效的整数！")
        continue

    count += 1
    print(f"你还有 {5-count} 次猜数机会。")
    # 4. 比较
    if guess > secret:
        print("大了")
    elif guess < secret:
        print("小了")
    else:
        print("猜对了！")
        break
else:
    print("很遗憾，猜错了！答案是：" +str(secret))