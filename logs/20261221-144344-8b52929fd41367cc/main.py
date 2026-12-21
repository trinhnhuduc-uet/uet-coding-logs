n=int(input().strip())
k=int(input())
i=0
y=0
while 0<=i+y<=k:
  while  0<=y<=k:
      if i*2-y==n and i+y==k:
        print("YES")
        break
print("NO")