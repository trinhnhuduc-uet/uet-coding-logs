n=eval(input())
d=[]
for i in n:
  s=0
  for y in range(i,len(n)):
    if n[y]<i :
      s+=1
  d.append(s)
print(s)
      

      