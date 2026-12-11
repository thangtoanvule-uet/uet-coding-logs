ds = list(map(int, input().split()))
Tang = True
Giam = True
for i in range(len(ds) - 1):
  if ds[i] >= ds[i+1]:
    Tang = False
  if ds[i] <= ds[i+1]:
    Giam = False

if Tang:
  print("Tang")
elif Giam:
  print("Giam")
else:
  print("Vo danh")
