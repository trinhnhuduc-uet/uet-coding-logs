a=list(map(int,input().split()))
b=[]
s=0
for i in (0,len(a)):
  for y in range (0,i+1):
    s=s+a[y]
  b.append(s)
print(b)
    