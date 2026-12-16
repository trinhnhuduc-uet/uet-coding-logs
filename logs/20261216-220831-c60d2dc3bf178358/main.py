n=int(input())
m=input()
i=1
L=[]
R=[]
if n<=0:
  print(0)

elif n>0 and n%2!=0:
  a=(n+1)/2
  while len(L)<=a or len(R)<=n-a:
    if i%13!=0 and i%2!=0 and len(L)<=a:
      L.append(i)
    elif i%13!=0 and i%2==0 and len(R)<=n-a:
      R.append(i)
    i=i+1
elif n>0 and n%2==0:
  a=(n)/2
  while len(L)<=a or len(R)<=n-a:
    if i%13!=0 and i%2!=0 and len(L)<=a:
      L.append(i)
    elif i%13!=0 and i%2==0 and len(R)<=n-a:
      R.append(i)
    i=i+1

if m=="L":
  print(L[-1])
else:
  print(R[-1])

    
    
  
