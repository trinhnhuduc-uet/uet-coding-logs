n=list(map(int,input().split()))
x= int(input().strip())
a=[]
for i in range (0,len(n)):
  for j in range(i+1,len(n)):
    if n[i]+n[j]==x :
      a.append((n[i],n[j]))
print(len(a))
print(a)