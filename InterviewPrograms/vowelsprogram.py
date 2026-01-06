input = "venkatesh"
vowels=0
const = 0

for ch in input:
    if ch =='i' or ch=='o' or ch == 'a' or ch =='e' or ch=='u' :
        vowels = vowels+1
    else:
        const= const+1
print("vowels = ", vowels)
print("const = " , const)