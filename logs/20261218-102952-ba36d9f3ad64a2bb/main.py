def bubble_sort(n):
  for i in range(0,len(n)-1):
    for j in range(i,len(n)-1):
      if n[i]>n[j]:
        n[i],n[j]=n[j],n[i]
  return *n
n=list(map(int,input().split()))
print(bubble_sort(n))