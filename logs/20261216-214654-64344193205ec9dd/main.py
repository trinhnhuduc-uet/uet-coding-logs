n=int(input())
m=input()
i=1
L=[]
R=[]
while len(L)+len(R)<=n:
  if i%13!=0 and i%2!=0:
    L.append(i)
  elif i%13!=0 and i%2==0:
    R.append(i)
  i=i+1
if m=="L":
  print(L[-1])
else:
  print(R[-1])
    
    
  
