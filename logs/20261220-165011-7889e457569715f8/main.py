n=int(input())
m=[]
for i in range(0,n):
  m.append(input().strip())
for i in range(0,len(m)) :
  if m[i]=='Nemo':
    k=i
print(k)
