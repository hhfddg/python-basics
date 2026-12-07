grades = {"小明": 85, "小红": 92, "小刚": 78}
print(grades)
print(grades["小红"])      
#print(grades["小强"])    # 试过：KeyError: '小强' 
print(grades.get("小刚"))       
print(grades.get("小强"))       
print(grades.get("小强", 0))    
grades["小强"] = 66     
grades["小明"] = 90     
print(grades)
print("小明" in grades)
print("大壮" in grades)
print(len(grades))
for name in grades:                 # 默认给的是键
    print(name)

for name in grades.keys():
    print(name)

for name, score in grades.items():  # 同时拿键和值
    print(name, score)
grades.pop("小刚")      # 删掉并返回被删的值
print(grades)
print(sum(grades.values()) / len(grades))
print(max(grades.values()))