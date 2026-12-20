ds = list(map(int, input().split()))
k = int(input())
tong = 0
for i in ds:
  if len(str(i)) == k:
    tong += i
print(tong)