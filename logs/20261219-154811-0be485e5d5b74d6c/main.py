n=list(input().split())
m=list(input().split())
s=0
k=[]
dau=",.?!;:"
for i in n:
  if i.strip(dau)!="":
     k.append(i.strip(dau))
for i in range(0,len(n)-1):
  if n[i:i+len(m)]==m:
    s=s+1
print(s)
print(k)

    
            
            

  
    

