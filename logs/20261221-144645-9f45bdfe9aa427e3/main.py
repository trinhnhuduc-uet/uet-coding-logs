n,k=map(int,input().split())
i=0
y=0
for i in range(0,k+1):
  while  0<=y<=k:
      if i*2-y==n and i+y==k:
        print("YES")
        break
      y+=1
  i+=1
  
