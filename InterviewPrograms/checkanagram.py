str1 = "cat"
str2 = "act"
map = {}

for ch in str1:
    map.setdefault(ch,0)
    map[ch]+=1
for ch in str2:
    map.setdefault(ch,0)
    map[ch]-=1

if any(map.values()):
    print("not anagram")
else:
    print(" anagram")
