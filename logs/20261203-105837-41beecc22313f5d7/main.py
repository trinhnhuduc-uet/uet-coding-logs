def is_perfect_number(x:int) -> bool:
    list1=[]
  for i in range (1,x):
    if x%i==0:
      list1.append(i)
  return sum(list1)

x = int(input())
print(is_perfect_number(x))