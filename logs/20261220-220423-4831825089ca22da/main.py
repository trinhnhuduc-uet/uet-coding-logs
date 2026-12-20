n=eval(input())
d=[]
for i in range(0,len(n)):
  s=0
  for y in range(i+1,len(n)):
    if n[y]<n[i] :
      s+=1
  d.append(s)
print(d)
      

      