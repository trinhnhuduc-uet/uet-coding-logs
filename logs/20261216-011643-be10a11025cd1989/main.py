def process_scores(data): 
  
  b=[]
  a=[]
  return(d)
  for x,z in data.items():
    a.append(z)
  tb=sum(a)/len(a)
  for c,d in data.items():
    if float(d)>tb:
      b.append(c)
  return (f"{tb:.2f}",b)

data = eval(input())
print(process_scores(data))