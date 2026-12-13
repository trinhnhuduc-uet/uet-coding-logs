name=input()
b=input().split("-")
c=int(input())
d={}
if int(b[2])<c:
  d['name']=name
  d['age']=int(c-int(b[2]))
  print(d)
else:
  print(f"Calculated age is negative ({c-int(b[2])}!)")
  
  
