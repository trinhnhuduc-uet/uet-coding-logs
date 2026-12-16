n=list(map(int,input().split()))
k=int(input())
a=[]

for i in range(k,len(n)):
  a.append(n[i])
for i in range(0,k):
  a.append(n[i])
print(tuple(a))
  
  