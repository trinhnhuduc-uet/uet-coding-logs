n=list(map(int,input().split()))
d={}
for i in n:
  if i >0:
    d[positives]+=1
  elif i<0:
    d[negatives]+=1
  else:
    d[zeros]+=1
print(d)