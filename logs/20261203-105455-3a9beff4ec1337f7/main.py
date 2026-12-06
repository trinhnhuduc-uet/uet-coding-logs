def is_prime_number(x:int) -> bool:
  if x==1 or x==0:
    return False
  else:
    for i in range (2,x):
       if x%i==0:
         return False
         break
    else:
      return True

x = int(input())
print(is_prime_number(x))