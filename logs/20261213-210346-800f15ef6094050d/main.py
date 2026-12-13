a=list(map(int,input().split()))
b=list(map(int,input().split()))
c=[]
if len(a)==0 or len(b)==0:
  print(c)
else:
  for i in a:
    if i in b:
       c.append(i)
  print(list(set(c)))