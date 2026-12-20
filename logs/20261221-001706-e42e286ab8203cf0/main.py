a=list(map(int,input().split()))
b=sorted([x for x in a if x%2==1])
j=0
for x in a:
  if x%2==1:
    print(b[j],end=" ")
    j+=1
  else:
    print(x,end=" ")