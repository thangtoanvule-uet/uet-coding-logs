ds = []
for i in range(4):
  chu = input()
  ds.append(chu)
kq = {}
kq[ds[0]] = "A"
kq[ds[1]] = "B"
kq[ds[2]] = "C"
kq[ds[3]] = "D"

dap_an = []
for key, value in sorted(kq.items()):
  dap_an.append(value)
print(*dap_an)