n=list(input().split())
k=int(input())
a={}
for i in range (0,len(n),2):
  mon=n[i]
  diem=int(a[i+1])
  a[mon]=diem
b={}
for mon,diem in a.items():
  if diem >k:
    b[mon]=diem
print(b)
  