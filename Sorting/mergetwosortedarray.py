arr = [2,3,4,5]
brr=[6,7,8,9]
crr=[]
i=j=0
al=len(arr)
bl=len(brr)

while i<al and j<bl:
    if arr[i]<brr[j]:
        crr.append(arr[i])
        i+=1
        crr
    else:
        crr.append(brr[j])
        j+=1
while i<al:
    crr.append(arr[i])
    i += 1
while j<bl:
    crr.append(brr[j])
    j += 1

print(crr)