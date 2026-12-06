def sum_of_digits(n: int) -> int:
  list1=[]
  while x>0:
    list1.append(x%10)
    x=x//10
  return sum(list1)
    

n = int(input())
print(sum_of_digits(n))