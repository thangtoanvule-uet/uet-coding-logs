ds = list(map(int, input().split()))
n = len(ds)
for i in range(0,n,2):
  min = i
  for j in range(i+2,n,2):
    if ds[j] < ds[min]:
      min = j
  ds[min], ds[i] = ds[i], ds[min]
print(ds)