str = "venakteshhstnk"
res={}

for ch in str:
    res[ch]=res.setdefault(ch,0)
    res[ch]+=1

for key in res:
 if res[key]==1:
      print(key)
      break