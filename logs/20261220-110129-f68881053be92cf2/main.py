ds = input().strip("[]").split(", ")
for i in range(len(ds)):
  ds[i] = int(ds[i])
for  j in range(len(ds)):
  dem = 0
  for k in range(j+1, len(ds)):
    if ds[k] < ds[j]:
      dem += 1
  ds[j] = dem
print(ds)