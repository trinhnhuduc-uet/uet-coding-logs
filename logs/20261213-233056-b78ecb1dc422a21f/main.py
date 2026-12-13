n=int(input().strip())
d={}
for i in range(n):
  key,value=input().strip().split()
  d[key]=int(value)
k=int(input().strip())
a={}
for key,value in d.items():
  if value>k:
    a[key]=value
if not a:
  print("EMPTY")
else:
  for key in sorted(a.keys()):
    print(key,a[key])
  