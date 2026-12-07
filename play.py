import random


def play():

    answer = random.randint(1, 100)
    guess = None
    count = 0
    while guess != answer:
        raw = input("请输入一个1到100之间的整数:")
        try:
            guess = int(raw)
        except ValueError:
            print("这不是整数，请重新输入")
            continue
        if guess < 1 or guess > 100:
            print("请输入 1 到 100 之间的数")
            continue
        count += 1
        if guess < answer:
            print("太小了，请再试一次。")
        elif guess > answer:
            print("太大了，请再试一次。")

    print("恭喜你，猜对了！答案是:", answer)
    return count


if __name__ == "__main__":
    history = []
    while True:
        times = play()
        print("你总共猜了", times, "次。")
        history.append(times)
        again = input("你想再玩一次吗？(y/n):").lower()
        if again == "y":
            continue
        elif again == "n":
            print("谢谢参与，再见！")
            print(f"共{len(history)}局，历史记录：{history}")
            avg = sum(history) / len(history)
            print(f"平均 {avg:.1f} 次，最好 {min(history)} 次")
            
            break
