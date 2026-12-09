# 1. 写文件（"w" 会清空原内容）
with open("demo.txt", "w", encoding="utf-8") as f:
    f.write("第一行\n")
    f.write("第二行\n")

# 2. 一次读全部
with open("demo.txt", encoding="utf-8") as f:
    print(repr(f.read()))

# 3. 读成列表
with open("demo.txt", encoding="utf-8") as f:
    print(f.readlines())

# 4. 逐行读（大文件用这个，不占内存）
with open("demo.txt", encoding="utf-8") as f:
    for line in f:
        print(repr(line))

# 5. 追加（"a" 不清空，接在末尾）
with open("demo.txt", "a", encoding="utf-8") as f:
    f.write("第三行\n")