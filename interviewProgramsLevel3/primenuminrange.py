import math

num=100

len=int(math.sqrt(num))+1
isprime=True

for i in range(1,100):
    for j in range(2,len):
        if i%j==0:
            isprime=False
            j+=1
    i+=1

if isprime:
    print(i,"isPrime")
else:
    print(i,"Not Prime")