def process_scores(data): 
  a=[]
  b=[]
  d=list(data)
  for i in range(0,len(d),2):
    a.append(int(d[i+1]))
  tb=sum(a)/len(a)
  for y in range(0,len(d),2):
    if float(d[i+1])>tb:
      b.append(d[i])
  return (f"{tb:.2f}",b)

data = eval(input())
print(process_scores(data))