n=eval(input())
a=[]

for i in range(0,len(n)):
  s=1
  m=0
  for j in range(i,len(n)):
    if n[i]<n[j]:
      s=s+1
      i=j
  a.append(s)
print(max(a))
      
      


      
    
  
  
