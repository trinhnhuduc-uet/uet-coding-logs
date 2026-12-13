a=map(int,input().split())
b=()
c=()
for i in a:
  if i%2==0:
    b=b+(i,)
  else:
    c=c+(i,)
print(tuple(b))
print(tuple(c))