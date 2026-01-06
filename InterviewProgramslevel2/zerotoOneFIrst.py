data = [0, 1, 0, 3, 12, 0, 9]
nonzero=0

for i in range(len(data)):
    if data[i]!=0:
        data[i],data[nonzero]=data[nonzero],data[i]
        nonzero+=1

print(data)
