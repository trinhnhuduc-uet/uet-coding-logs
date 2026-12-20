n=list(input().split().strip(","))
m=list(input().split())
s=0

for i in n:
  if i==m:
    s=s+1
print(s)
print(n)
print(m)