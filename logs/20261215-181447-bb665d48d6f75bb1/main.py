n=eval(input())
m=eval(input())
k={}
for a,b in n.items():
  if a not in m:
    m[a]=b
  else:
    m[a]+=b
s=list(m)
for i in range(1,len(s),2):
  if s[i]>s[i+2]:
    s[i],s[i+2]=s[i+2],s[i]
    s[i-1],s[i+1]=,s[i+1],s[i-1]
for i in range(0,len(s)-1,2):
  k[s[i]]=s[i+1]
print(k)
  
    