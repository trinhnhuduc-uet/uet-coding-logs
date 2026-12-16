def process_scores(data):
  a=[]
  b=[]
  c=[]
  if not data:
    return (0.0,[])
  else:
   for i in data:
     a.append(list(i))
   for i in a:
     b.append(i[1])
   tb=sum(b)/len(b)
   for i in data:
     if i[1]>=tb:
       c.append(i[0])
    
      
   
    
    
    return (float(f'{tb:.1f}'),sorted(c))
  
      
  

data = eval(input())
print(str(process_scores(data)).replace("'",'"'))