lista = [10, 20, 30,40]
listb = [30,40, 50, 60]
map=[]

for num in lista:
    if num in listb not in map:
        map.append(num)

print(map)
