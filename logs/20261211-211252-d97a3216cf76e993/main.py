ds = list(input().split())
k = int(input())
kq = {}
for i in range(0, len(ds), 2):
  key = ds[i]
  value = int(ds[i+1])
  if value > k:
    kq[key] = value
print(kq)
    