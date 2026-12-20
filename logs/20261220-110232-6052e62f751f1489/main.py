def hop_so(x):
  if x < 4:
    return False
  for i in range(2,int(x**(1/2))+1):
    if x % i == 0:
      return True
  return False
ds = []
kq = []
n = int(input())
for x in range(2, n):
  if hop_so(x):
    ds.append(x)
  else:
    if len(ds) > len(kq):
      kq = ds
    ds = []
if len(ds) > len(kq):
  kq = ds
for i in range(len(kq)):
  kq[i] = str(kq[i])
print(", ".join(kq))
  