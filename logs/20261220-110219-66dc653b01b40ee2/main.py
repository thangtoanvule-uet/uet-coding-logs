ds = input().strip()
s = []
ngoac = {")": "(", "]": "[", "}": "{"}
hop_le = True
for i in ds:
  if i in "([{":
    s.append(i)
  elif i in ")]}":
    if not s or s.pop() != ngoac[i]:
      hop_le = False
      break
if hop_le and len(s) == 0:
  print("YES")
else:
  print("NO")
