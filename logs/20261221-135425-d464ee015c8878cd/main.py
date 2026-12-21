a=int(input())
b=int(input())
c=int(input())
d=int(b**2-4*a*c)
if a==0 and b==0 and c==0:
  print("Vo so nghiem")
elif a==0 and b==0:
  print("Vo nghiem")
elif a==0:
  print(f"Nghiem x= {(-c/b):.2f}")
elif d==0:
  print(f"Nghiem kep x= {((-b+d**(0,5))/(2*a)):.2f}")
elif d<0:
  print("Vo nghiem")
elif d>0:
  x1=((-b-d**(0.5))/(2*a))
  x2=((-b+d**(0.5))/(2*a))
  print(f"Nghiem x1= {x1:.2f}, x2= {x2:.2f}")


  
