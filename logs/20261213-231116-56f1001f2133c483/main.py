name=input()
b=list(map(int,input().split(-)))
c=int(input())
d={}
if b[2]<c:
  d[name]=name
  d[age]=int(c-b[2])
else:
  print(f"Calculated age is negative ({c-b[2]}) ")
  
  
