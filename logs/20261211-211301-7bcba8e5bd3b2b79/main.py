ds = list(map(int, input().split()))
tong = 0
for i in range(1,len(ds)-1):
  if ds[i] > ds[i+1] and ds[i] > ds[i-1]:
    tong += ds[i]
print(tong)