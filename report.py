# 1. 读 → 字典
scores = {}
with open("data.txt", encoding="utf-8") as f:
    for line in f:
        name, score = line.strip().split(",")
        scores[name] = int(score)

# 2. 平均
avg = sum(scores.values()) / len(scores)

# 3. 最高
best = max(scores, key=scores.get)

# 4. 排序 + 写入
ranked = sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
lines = [f"平均分: {avg:.1f}", f"最高分: {best} ({scores[best]})", "排名:"]
for i, (name, score) in enumerate(ranked, start=1):
    lines.append(f"{i}. {name} {score}")

text = "\n".join(lines)
print(text)

with open("report.txt", "w", encoding="utf-8") as f:
    f.write(text)