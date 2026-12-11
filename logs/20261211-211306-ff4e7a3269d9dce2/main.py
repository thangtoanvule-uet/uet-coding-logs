n = int(input())
records = []
for i in range(n):
  course, score = input().split()
  records.append((course, int(score)))
  
def sum_scores_by_course(records):
  kq = {}
  for course, score in records:
    kq[course] = kq.get(course, 0) + score
  return kq 

kq = sum_scores_by_course(records)
for course, score in kq.items():
  print(course, score)
    