n, t = map(int, input().split())
ds_thang = [31,29,31,30,31,30,31,31,30,31,30,31]
ngay = 0
if t < 1 or t > 12 or n < 1 or n > ds_thang[t-1]:
  print("invalid")
else:
  if t > 1:
    for i in range(t-1):
      ngay += ds_thang[i]
  ngay += n
  print(ngay)
      