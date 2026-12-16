n,m =map(int,input().split())
a=[]
if n>=1 and m>1:
  for i in range(n,m+1):
    for y in range(2,i):
      if i%y==0:
        break
    else:
      a.append(i)
  if len(a)>0:
    print(sum(a))
  else:
    print(0)
else:
  print(0)