n,k=map(int,input().split())

a=[]
if k<0:
  print("NO")


elif k>=0:
  for i in range(0,k+1):
    for y in range(0,k+1):
      if i*2-y==n and i+y==k:
        a.append(i)
        break
  if len(a)>0:
    print("YES")
  else:
    print("NO")

  
    
    



  
