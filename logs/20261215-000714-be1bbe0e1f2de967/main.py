n=list(input().split())
d={}
for i in range (0,len(n)-1,2):
  print(i)
  if n[i] not in d:
    d[n[i]]=n[i+1]
    print(1)
  else:
    d[n[i]].append(n[i+1])
print(d)
  