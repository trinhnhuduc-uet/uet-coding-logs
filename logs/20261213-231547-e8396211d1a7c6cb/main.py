name=input()
b=input().split("-").strip()
c=int(input())
d={}
if b[2]<c:
  d['name']=name
  d['age']=int(c-b[2])
  print(d)
else:
  print(f"Calculated age is negative ({c-b[2]})")
  
  
