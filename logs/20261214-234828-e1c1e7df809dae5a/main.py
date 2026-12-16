n=list(map(int,input().split()))
k=int(input())
a=[]
if len(n)>1:
  for i in range(k,len(n)):
    a.append(n[i])
  for i in range(0,k):
    a.append(n[i])
  print(tuple(a))
elif len(n)==1:
  print((n[0],))
  
  