ds1 = list(map(int, input().split()))
ds2 = list(map(int, input().split()))
t = 0
h = 0
kq = []
tang = True
if (ds1[0] > ds1[1]) or (ds2[0] > ds2[1]):
  tang = False
while h < len(ds1) and t < len(ds2):
  if tang:
    if ds1[h] < ds2[t]:
      kq.append(ds1[h])
      h += 1
    else:
      kq.append(ds2[t])
      t += 1
  else:
    if ds1[h] > ds2[t]:
      kq.append(ds1[h])
      h += 1
    else:
      kq.append(ds2[t])
      t += 1
kq.extend(ds1[h:])
kq.extend(ds2[t:])
print(*kq)
  