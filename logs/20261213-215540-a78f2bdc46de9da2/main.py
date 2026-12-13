a=list(map(int,input().split()))
b=[]
for i in range(0,len(a)):
  if a[i]>a[i+1]:
    b.append(a[i])
if len(a)==len(b):
  print("Giam")
elif len(b)==0:
  print("Tang")
else:
  print("Vo danh")