chuoi=input().split()
a={}

for i in chuoi:
    if i in a:
      a[i]+=1
    else:
      a[i]=1
print(a)
    