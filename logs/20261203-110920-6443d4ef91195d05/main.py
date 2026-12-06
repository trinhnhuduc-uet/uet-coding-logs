def sum_of_digits(n: int) -> int:
  list1=[]
  while n>0:
    list1.append(n%10)
    n=n//10
  return sum(list1)
    

n = int(input())
print(sum_of_digits(n))