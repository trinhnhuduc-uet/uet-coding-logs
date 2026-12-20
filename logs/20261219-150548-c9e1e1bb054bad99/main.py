n=eval(input())
m=eval(input())
b=[]
for i in m:
  a=[]
  for y in n:
    if y[0]<=i<=y[1] :
      a.append(y[1]-y[0]+1)
  if len(a)==1:
    b.append(min(a))
  else:
    b.append(-1)
print(b)
  
  