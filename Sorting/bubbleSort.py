data = [1, 3, 4, 8, 20,7,5,8,14,34]
num=len(data)

for i in range (num):
    for j in range(0,num-1-i):
        if data[j]>data[j+1]:
            temp=data[j]
            data[j]=data[j+1]
            data[j+1]=temp

print(data)




