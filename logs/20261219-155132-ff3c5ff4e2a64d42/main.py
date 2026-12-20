n=list(input().split())
m=list(input().split())
s=0
k=[]
h=[]
dau=",.?!;: "
for i in n:
  if i.strip(dau)!="":
     k.append(i.strip(dau))
for i in m:
  if i.strip(dau)!="":
    h.append(i.strip(dau))
  
for i in range(0,len(k)-1):
  if k[i:i+len(h)]==h[]:
    s=s+1
print(k)


    
            
            

  
    

