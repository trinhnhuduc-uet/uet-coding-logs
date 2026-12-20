n=eval(input())
a=[]

for i in range(0,len(n)-1):
  if int(n[i])<int(n[i+1]):
    b=[]
    x=i
    s=0
    print(i)
    while n[x]<n[x+1] and x+1<=len(n)-1:
      x=x+1
      s=s+1
    a.append(s)
    print(n[x],n[x+1])
    print(x+1)
    print(s)


      
    
  
  
