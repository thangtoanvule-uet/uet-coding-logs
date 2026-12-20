ds = list(map(int, input().split()))
k = int(input())
n = len(ds)
for i in range(n):
  if len(str(ds[i])) == k:
    min = i
    for j in range(i+1, n):
      if ds[j] < ds[min] and len(str(ds[j])) == k:
        min = j
    ds[i], ds[min] = ds[min], ds[i]
print(*ds)