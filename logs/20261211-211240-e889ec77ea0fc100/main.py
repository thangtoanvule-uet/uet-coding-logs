ds = list(input().split())
kq = {}
for i in ds:
  kq[i] = kq.get(i, 0) + 1
print(kq)