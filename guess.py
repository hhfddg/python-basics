import random
answer = random.randint(1, 100)
guess = None
count = 0
while guess != answer:
    guess = int(input("请输入一个1到100之间的整数:"))
    count += 1
    if guess < answer:
        print("太小了，请再试一次。")
    elif guess > answer:
        print("太大了，请再试一次。")
    
print("恭喜你，猜对了！答案是:", answer)
print("你总共猜了", count, "次。")

    
    