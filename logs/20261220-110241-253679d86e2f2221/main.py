ds = list(map(int, input().split()))
n = len(ds)
for i in range(n):
  if ds[i] % 2 != 0:
    min = i
    for j in range(i+1, n):
      if ds[j] < ds[min] and ds[j] % 2 != 0:
        min = j
    ds[i], ds[min] = ds[min], ds[i]
print(*ds)
      
  
  