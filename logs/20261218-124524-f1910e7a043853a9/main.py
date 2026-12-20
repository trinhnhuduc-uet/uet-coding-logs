n=eval(input())
a=[1]*len(n)
if len(n)==0:
  print(0)
else:
  for i in range(1,len(n)):
    for j in range(0,i):
      if n[i]>n[j]:
        a[i]=max(a[i],a[j]+1)
        print((a[i],a[j]+1))
      
  print(max(a))
      
      


      
    
  
  
