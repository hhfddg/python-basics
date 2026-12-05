scores =[3,7,5,9,2]
print(scores[0])
print(scores[2])
print(scores[-1])
scores.append(6)
print(scores)
print(len(scores))
for s in scores:
    print(s)
print(scores[1:4])
print(scores[:2])
print(scores[3:])
print(sum(scores) / len(scores))
