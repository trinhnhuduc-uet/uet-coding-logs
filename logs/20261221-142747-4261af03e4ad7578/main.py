def classifyNumber(n):
  a=[]
  if n==0:
    return -1
  elif n<0:
    return 1
  else:
    for i in range(1,n):
      if n%i==0:
        a.append(i)
    if sum(a)==n:
      return 0
    elif sum(a)<n:
      return -1
    elif sum(a)>0:
      return 1
  
  
  
  

n = int(input())
print(classifyNumber(n))