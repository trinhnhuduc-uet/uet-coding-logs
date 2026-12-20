def bubble_sort(n):
  for i in range(0,len(n)):
    for j in range(i,len(n)):
      if n[i]>n[j]:
        n[i],n[j]=n[j],n[i]
  for i in n:
    return (i,end==" ")
n=list(map(int,input().split()))
print(bubble_sort(n))