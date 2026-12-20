n=list(input().split())
k=int(input())
i=sum(int(y) for y in n if len(y)==k)
print(i)