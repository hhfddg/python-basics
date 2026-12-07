try:
    age = int(input("你多大了："))
    print("年龄是", age)
except ValueError:
    print("这看起来不是一个数字")
try:
    a = int(input("被除数："))
    b = int(input("除数："))
    print(a / b)
except ValueError:
    print("输入的不是整数")
except ZeroDivisionError:
    print("除数不能是 0")
try:
    n = int(input("数字："))
except ValueError:
    print("不是数字")
else:
    print("转换成功，平方是", n * n)
finally:
    print("这段无论如何都会执行")
while True:
    n = input("输入一个整数（q 退出）：")
    if n == "q":
        break
    try:
        s = int(n)
        print("你输入了", s)
    except ValueError:
        print("不是整数，再试一次")
