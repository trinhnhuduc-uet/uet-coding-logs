a=list(map(int,input().split()))
tang=0
giam=0
for i in range(0,len(a)-1):
  if a[i]>a[i+1]:
    giam=giam+1
  elif a[i]<a[i+1]:
    tang=tang+1

if len(a)==giam+1:
  print("Giam")
elif len(a)==tang+1:
  print("Tang")
else:
  print("Vo danh")