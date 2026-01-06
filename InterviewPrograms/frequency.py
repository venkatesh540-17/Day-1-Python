str = "venkateessshh"
freq = {}

for ch in str:
         # freq.setdefault(ch,0)
         # freq[ch] +=1
         if ch in freq:
             freq[ch]=freq[ch]+1
         else:
             freq[ch]=1


print(freq)