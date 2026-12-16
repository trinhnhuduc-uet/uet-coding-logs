a,b,c=map(int,input().split())
if a<=0 or b<=0 or c<=0 or a+b<=c or a+c<=b or b+c<=a:
  print("Khong phai tam giac")
else:
  if a==b==c:
    print("Tam giac deu")
  elif a==b or b==c or a==c:
    print("Tam giac can")
  else:
    print("Tam giac thuong")