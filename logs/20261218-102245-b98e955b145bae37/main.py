def count_occurrences(arr:list,x:int)->int:
  n=0
  for i in arr:
    if int(i)==x:
      n=n+1
  return n
arr=list(map(int,input().split()))
x=int(input())
print(count_occurrences(arr,x))