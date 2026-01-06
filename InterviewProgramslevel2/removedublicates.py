data = [5, 1, 5, 2, 8, 1, 9, 2]
seen=set()
mark=[]
for num in data:
    if num not in seen:
       seen.add(num)
       mark.append(num)

print(mark)
print(seen)