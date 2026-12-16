n=list(map(int,input().split()))
b={}
for i in n:
  if i not in b:
    b[i]=1
  else:
    b[i]+=1
h={}
print(b)
for a,b in b.items():
  h[b]=a
print(h)