def index_of_k(arr, k) -> int:
  i=0
  while arr(i) !=k:
    i=i+1
  if i<=len(arr):
    return i+1
  else:
    return -1

if __name__ ==  "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print (index_of_k(arr, k))