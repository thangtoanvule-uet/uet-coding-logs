s = input()
ds = []
i = 0
while i < len(s):
  if s[i].isdigit():
    j = i
    while j < len(s) and s[j].isdigit():
      j += 1
    ds.append(int(s[i:j]))
    i = j
  else:
    i += 1
tong = 0
for i in ds:
  tong += i
if tong % len(ds) == 0:
  tb = tong // len(ds)
else:
  tb = tong / len(ds)
print(tong, tb)