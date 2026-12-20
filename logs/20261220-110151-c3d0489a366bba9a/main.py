ds = input().strip("[] ").split(",")
kq = {}
for i in ds:
  kq[int(i)] = kq.get(int(i), 0) + 1
so = 0
for k,v in kq.items():
  if v > (len(ds)/2):
    so = k
if so == 0:
  print("not found")
else:
  print(so)
    
  