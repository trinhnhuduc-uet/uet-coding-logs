def classifyNumber(n):
  a=[]
  for i in range(1,n):
    if n%i==0:
      a.append(i)
  if sum(a)==n:
    print("0")
  elif sum(a)<n:
    print("-1")
  elif sum(a)>0:
    print("1")
  

n = int(input())
print(classifyNumber(n))