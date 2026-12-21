n,k=map(int,input().split())
i=0
y=0
a=[]
for i in range(0,k+1):
  for y in range(0,k+1):
    if i*2-y==n and i+y==k:
      a.append(i)
      break
    y+=1
    i+=1
if len(a)>0:
  print("YES")
else:
  print("NO")

  
