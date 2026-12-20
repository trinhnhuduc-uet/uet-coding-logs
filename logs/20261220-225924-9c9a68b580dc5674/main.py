n=sorted(list(map(int,input().split())))
b=[]
for i in range(0,len(n)):
  s=1
  for y in range(i+1,len(n)):
    if n[i]-n[y]==1 or n[i]==n[y]:
      s+=1
      print(s)
  b.append(s)
  print(s)
   
print(max(b))

      
      
    