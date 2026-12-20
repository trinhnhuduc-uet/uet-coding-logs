a=list(map(int,input().split())))
c=sorted(a[0::2])
a[0::2]=c
print(*a)