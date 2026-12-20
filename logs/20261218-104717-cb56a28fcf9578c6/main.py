n=list(map(int,input().split()))
d={}
for i in range(0,len(n)):
    if n[i] not in d:
      d[n[i]]=1
    else:
      d[n[i]]+=1
a=max(d.keys())
print(d.values())
for b,c in d.items():
  if c==a:
    print(f"{b} xuat hien nhieu nhat, som nhat, {a} lan")
    