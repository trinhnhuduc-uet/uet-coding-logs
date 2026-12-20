n=list(input().split())
m=list(input().split())
s=0
k=[1:len(n):len(m)]
for i in n:
  if i==m:
    s=s+1
print(s)
print(k)