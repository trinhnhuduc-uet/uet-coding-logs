def binary_search(arr,left,right,target):
  
  while right<=left and mid =(right+left)//2:
    print(left,right)
    if arr[mid]==target:
      return mid+1
    elif arr[mid]>target:
      left=left-1
      print(arr[mid])
    elif arr[mid]<target:
      right=right+1
    
  return -1
arr=list(map(int,input().split()))
target=int(input().strip())
right=0
left=len(arr)-1

print(binary_search(arr,left,right,target))


    
