n=list(map(int,input().split(",")))
a=[]
for i in range(0,len(n)):
  if n[i]<n[i+1]:
    x=0
    s=0
    while n[x]<n[x+1]:
      s=s+1
      x=x+1
    a.append(s)
print(max(a))
      
      
    
  
  
