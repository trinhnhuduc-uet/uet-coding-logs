# TODO: Nếu n chưa dương, tiếp tục đọc bằng input().
# TODO: Kiểm tra số dương đầu tiên có nguyên tố không; in True hoặc False.
n=int(input().strip())
if n<=0:
  while n<=0: 
    n=int(input().strip())
  
if n==1:
  print("False")

elif n>1:
  a=[]
  for i in range(2,n):
    if n%i==0:
      a.append(i)
      break
  if len(a)>0:
    print("False")
  else:
    print("True")