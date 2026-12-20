n=int(input())
m=list(map(int,input().split()))
b=[]
for i in range (n-1,-1,-1):
  print(i)
  if m[i]==7:
    b.append(i)
if len(b)==0:
  print("Not found")
else:
  print(*b)
      