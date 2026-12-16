n=input().split()
d={}
for i in n:
  k,v=i.split(":",1)
  if k not in d:
    print(k)
    d[k]=[v]
  else:
    d[k]+=[v]
print(d)
  
  