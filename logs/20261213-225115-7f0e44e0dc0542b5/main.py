def sum_scores_by_course(records):
  b={}
  for course,score in records:
    if course not in b:
      b[course]=score
    else:
      b[course]+=score
  return b
a=input().split()
records=[]
for i in range (0, len(a)-1,2):
  course=a[i]
  score=int(a[i+1])
  records.append((course,score))
print(sum_scores_by_course(records))