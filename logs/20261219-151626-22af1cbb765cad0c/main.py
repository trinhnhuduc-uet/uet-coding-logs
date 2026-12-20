n=list(input().split())
m=list(input().split())
s=0
k=n.[0:len(n)-1:len(m)]
for i in n:
  if i==m:
    s=s+1
print(s)
print(n)
print(m)