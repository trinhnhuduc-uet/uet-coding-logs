m=list(map(int,input().split()))
a=[]
b=[]
for i in m:
  if i%2==0:
    a.append(i)
  else:
    b.append(i)
c=sorted(b)
print(sorted(a),c[::-1])