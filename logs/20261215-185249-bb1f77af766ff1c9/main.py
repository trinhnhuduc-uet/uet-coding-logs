n=list(map(int,input().split()))
b={}
for i in n:
  if str(i) not in b:
    b[str(i)]=1
  else:
    b[str(i)]+=1
print(dict(sorted(b.items())))