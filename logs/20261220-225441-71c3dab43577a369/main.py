n=sorted(list(map(int,input().split())))
b=[]
for i in range(0,len(n)):
  s=1
  z=1
  for y in range(i+1,len(n)):
    if n[i]-n[y]==1:
      s+=1
    elif n[y]-n[i]==1:
      z+=1
  b.append(max(s,z))
print(b)
      
      
    