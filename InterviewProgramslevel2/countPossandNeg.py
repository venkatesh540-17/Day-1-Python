my_numbers = [10, -5, 2, 0, 7, -1, 3, -9, 0, 15]
poss=0
neg=0

for num in my_numbers:
    if num>0:
        poss+=1
    elif num<0:
        neg+=1
print(poss)
print(neg)