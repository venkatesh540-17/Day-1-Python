import math
isprime=True
num=28

for i in range(2,int(math.sqrt(num))+1):
    if num%i==0:
        isprime=False
        break;


if isprime:
    print("prime")
else:
    print("not Prime")