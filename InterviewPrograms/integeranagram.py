list = [1,22,33,444,3333,555,111,2222,44,33,22]
res = {}

for num in list:
    key = len(str(num))

    if key in res:
        res[key].append(num)

    else:
        res[num] = [num]

print(res)
