a=int(input().split())
b=int(input().split())
c=[]
for i in a:
  if a[i] in b:
    c.append(a[i])
print(c)