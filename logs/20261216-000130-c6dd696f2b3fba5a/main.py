a,b,c=map(int,input().split())
if a<=0 or b<=0 or c<=0:
  print("Khong phai tam giac")
else:
  if a+b>c and b+c>a and a+c>b:
    if a==b==c:
      print("Tam giac deu")
    elif a==b or b==c or a==c:
      print("Tam giac can")
  elif a+b==c or b+c==a or a+c==b:
    print("Khong phai tam giac")
  else:
    print("Tam giac thuong")