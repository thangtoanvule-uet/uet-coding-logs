a = list(map(int, input().split()))
if len(a) <= 0:
  print()
else:
  dem = [a[0]]
  dai_nhat = [a[0]]
  for i in range(1,len(a)):
    if a[i] > a[i-1]:
      dem.append(a[i])
    else:
      if len(dem) > len(dai_nhat):
        dai_nhat = dem
      dem = [a[i]]
  if len(dem) > len(dai_nhat):
    dai_nhat = dem

print(*dai_nhat)
        