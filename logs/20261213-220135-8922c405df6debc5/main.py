a=list(input().split())
b=[]
for i in range(0,len(a)-1):
  if a[i]>a[i+1]:
    b.append(a[i])
print(b)
if a[-1]<a[-2]:
  b.append(a[-1])

if len(a)==len(b):
  print("Giam")
elif len(b)==0:
  print("Tang")
else:
  print("Vo danh")