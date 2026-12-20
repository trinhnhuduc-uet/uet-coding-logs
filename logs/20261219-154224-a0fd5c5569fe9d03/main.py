n=list(input().split())
m=list(input())
s=0
k=[]
dau=",.?!;:"
for i in n:
  if i.strip(dau)!="":
     k.append(i.strip(dau))
for i in range(0,len(n)-1):
  if n[i:i+len(m)-1]==m:
    s=s+1
    print(n[i:i+len(m)-1])
    
            
            

  
    

