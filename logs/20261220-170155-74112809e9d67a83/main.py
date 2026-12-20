m=eval(input())
a=[]
b=[]
for i in m:
  if i%2==0:
    a.append(i)
  else:
    b.append(i)
c=sorted(b)[::-1]
d=[]
for i in sorted(a):
  d.append(i)
for i in c:
  d.append(i)
print(d)
  
