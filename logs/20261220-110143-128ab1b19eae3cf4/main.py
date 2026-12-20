ds = list(map(int, input().split()))
do_dai = 0
for i in ds:
  dem = 0
  min_max = False
  for j in ds:
    if i == j:
      dem += 1
    elif i == j - 1:
      dem += 1
      min_max = True
  if min_max:
    do_dai = max(do_dai,dem)
print(do_dai)