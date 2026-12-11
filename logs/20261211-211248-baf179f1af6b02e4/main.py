ds1 = list(map(int, input().split()))
ds2 = list(map(int, input().split()))
kq = ()
for i in ds1:
  for j in ds2:
    if i == j:
      kq += (i,)
kq = set(kq)
print(sorted(kq))