n=list(input().split())
m={}
for i in range(0,len(n),2):
  m[n[i+1]]=n[i]
print(m)