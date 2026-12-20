a = list(map(int,input().split()))
if a:
  b = [[x] for x in a]
  for i in range(1, len(a)):
      if a[i] > a[i - 1]:
        b[i] = b[i - 1] + [a[i]]
  print(*max(b, key=len))