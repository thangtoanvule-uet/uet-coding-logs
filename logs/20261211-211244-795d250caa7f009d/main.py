ds = list(map(int, input().split()))
chan = ()
le = ()
for i in ds:
  if i % 2 == 0:
    chan += (i,)
  else:
    le += (i,)
print(f"{chan}\n{le}")