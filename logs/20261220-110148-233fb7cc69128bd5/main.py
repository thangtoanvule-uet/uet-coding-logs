ds = list(map(int, input().split()))
kq = {}
for i in ds:
  kq[i] = kq.get(i, 0) + 1
tong = 0
for key,value in kq.items():
  if value > key:
    tong += (value - key)
  elif value < key:
    tong += value
print(tong)
    
  