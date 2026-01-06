data = [1, 3, 4, 8, 20]
left = 0
right = len(data)-1

while left<right:
    temp = data[left]
    data[left]=data[right]
    data[right]=temp
    left+=1
    right-=1
print(data)