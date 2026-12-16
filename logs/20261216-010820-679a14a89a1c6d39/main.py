def process_scores(data): 
  a=[]
  b=[]
  for i in range(0,len(data),2):
    a.append(int(data[i+1]))
  tb=sum(a)/len(a)
  for y in range(0,len(data),2):
    if float(data[i+1])>tb:
      b.append(data[i])
  return (f"{tb:.2f}",b)
  
    
  
  
    return

data = eval(input())
print(process_scores(data))