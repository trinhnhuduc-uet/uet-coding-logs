a=map(int,input().split())
b=map(int,input().split())
c=[]
for i in a:
  if i in b:
    c.append(i)
print(c)