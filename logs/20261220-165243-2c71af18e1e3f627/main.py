n=int(input())
m=[]
for i in range(0,n):
  m.append(input().strip())
for i in range(0,len(m)) :
  if m[i]=='Nemo':
    k=i
if k==len(m)-1:
  print(f"{m[k-1]} and {m[0]}")
else:
  print(f"{m[k-1]} and {m[k+1]}")
