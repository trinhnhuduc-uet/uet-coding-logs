n=int(input())
m=int(input())
a=[]
d=[]
i=n
while i>1:
  a.append(n-(n//10)*10)
  n=n//10
  i=i/10
c=a[::-1]
for i in range(0,len(c)):
  if i ==max(c[i:len(c)+1]):
    d.append(i)
print(d)
  
  