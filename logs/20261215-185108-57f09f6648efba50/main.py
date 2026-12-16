n=list(map(int,input().split()))
b={}
for i in n:
  if i not in b:
    b['i']=1
  else:
    b['i']+=1
print(dict(sorted(b.items())))