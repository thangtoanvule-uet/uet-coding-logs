n = int(input())
ds = []
for i in range(n):
  chu, so = input().split()
  ds.append((chu, int(so)))
k = int(input())
kq = {}
for chu, so in ds:
  if so > k:
    kq[chu] = kq.get(chu, 0) + so

if len(kq) == 0:
  print("EMPTY")
else:
  for chu in sorted(kq):
    print(chu, kq[chu])