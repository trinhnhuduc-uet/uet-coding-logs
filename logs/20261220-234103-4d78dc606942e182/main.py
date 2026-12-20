a=eval(input())
c=k=0
for x in a:
  if k==0: 
    c=x
  elif x==c:
    k+=1
  else:
    k-=1
if a.count(c)>len(a)//2:
  print(c)
else:
  print("not found")