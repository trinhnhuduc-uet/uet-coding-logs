def index_of_k(arr, k) -> int:
  i=0
  for i in range (len(arr)+1):
    if arr[i]==k:
      return i+1
      break
    else:
      return -1
      
if __name__ ==  "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print (index_of_k(arr, k))