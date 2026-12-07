grade = {"小明": 85, "小红": 92, "小刚": 78}
average = sum(grade.values()) / len(grade)
print(f"平均分为:{average:.1f}")
students_max = max(grade, key=grade.get)
print(f"最高分:{students_max}, {grade[students_max]}")
sorted_grade = sorted(grade.items(), key=lambda kv: kv[1], reverse=True)
print("成绩从高到低排序:")
for student, score in sorted_grade:
    print(f"{student}: {score}")
