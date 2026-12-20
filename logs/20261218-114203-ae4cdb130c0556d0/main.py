n=eval(input())
a=[]

for i in range(0,len(n)-1):
  if int(n[i])<int(n[i+1]):
    b=[]
    x=i
    s=0
    
    while n[x-1]<n[x] and x<=len(n)-1:
      x=x+1
      s=s+1
      print(n[x],n[x+1])
      print(x+1)
      print(s)


      
    
  
  
