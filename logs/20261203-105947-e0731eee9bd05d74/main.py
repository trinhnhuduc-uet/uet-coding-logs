def is_perfect_number(x:int) -> bool:
    list1=[]
  for i in range (1,x):
    if x%i==0:
      list1.append(i)
  if sum(list1)==x:
    return True
  else:
    return False

x = int(input())
print(is_perfect_number(x))