amount = float(input("消费金额："))
rate = float(input("小费比例："))
tip = amount * rate
total = amount + tip
print(f"小费：{tip:.2f}")
print(f"总额：{total:.2f}")