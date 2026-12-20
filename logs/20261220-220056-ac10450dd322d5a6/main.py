n=eval(input())
d={}
for i in n:
  for y in range(i,len(n)):
    if n[y]<i and n[y] not in d:
      d[i]=1
    elif n[y]<i and n[y] in d:
      d[i]+=1
print(d)
      