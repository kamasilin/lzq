# #计算100以内所有奇数的和。
# sum = 0
# n = 99
# while n > 0:
#     sum += n
#     n -= 2
# print(sum)

# for循环可以遍历任何序列的项目，如一个列表或者一个字符串。
# L  =["Bart","Bob","Ann","Michael"]
# for i in L:
#     print("Hello,",i,"!") 

# break语句可以提前结束循环，continue语句可以提前结束本次循环，直接开始下一次循环。
# n = 1
# while n <= 100:
#     if n >= 20:
#         break  
#     print(n)
#     n += 1
# print("END")

# n = 0
# while n < 100:
#     n += 1      
#     if n % 2 == 0:
#         continue
#     print(n)
# dict zidian
# d = {"a": 1, "b": 2, "c": 3}
# for key in d:
#     print(key, ":", d[key])
# # print("a" in d)  # True
# print(d.get("d"))  # 1

# # print(abs(-0.21))  
# n1 = 400
# n2 = 300
# print(hex(n1+n2))  # 0x190)

# def my_abs(x):
#     if x >= 0:
#         return x
#     else:
#         return -x

# print(my_abs(-99))  # 99

# def power(x, n=2):
#     s = 1
#     while n > 0:
#         s *= x
#         n -= 1
#     return s

# print(power(5, 10))  # 9765625
# print(power(17))  # 17*17
# 可变参数
def mul(*numbers):
    if len(numbers) == 0:
        raise TypeError('mul()至少需要一个参数')
    result = 1
    for n in numbers:
        result *= n
    return result

# 测试
print('mul(5) =', mul(5))
print('mul(5, 6) =', mul(5, 6))
print('mul(5, 6, 7) =', mul(5, 6, 7))
print('mul(5, 6, 7, 9) =', mul(5, 6, 7, 9))
if mul(5) != 5:
    print('mul(5)测试失败!')
elif mul(5, 6) != 30:
    print('mul(5, 6)测试失败!')
elif mul(5, 6, 7) != 210:
    print('mul(5, 6, 7)测试失败!')
elif mul(5, 6, 7, 9) != 1890:
    print('mul(5, 6, 7, 9)测试失败!')
else:
    try:
        mul()
        print('mul()测试失败!')
    except TypeError:
        print('测试成功!')
