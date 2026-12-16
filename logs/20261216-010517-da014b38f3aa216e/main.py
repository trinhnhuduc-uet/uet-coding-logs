def process_scores(data): 
  a=[]
  b=[]
  for i in range(0,len(data),2):
    a.append(int(data[i+1]))
  tb=sum(a)/len(a)
  print(tb)
  
    
  
  
    return

data = eval(input())
print(process_scores(data))