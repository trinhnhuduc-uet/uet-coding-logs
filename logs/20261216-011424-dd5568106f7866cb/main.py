def process_scores(data): 
  d=list(data.items())
  b=[]
  a=[]
  return(d)
  for i in range(0,len(data),2):
    a.append(data[i+1])
  tb=sum(a)/len(a)
  for y in range(0,len(data),2):
    if data[i+1]>tb:
      b.append(data[i])
  return (f"{tb:.2f}",b)

data = eval(input())
print(process_scores(data))