ds = input()
s =len(ds)
min = int(ds)
for i in range(s):
  for j in range(i+1,s):
    l = list(ds)
    l[i],l[j] = l[j],l[i]
    so_moi = int("".join(l))
    if so_moi < min:
      min = so_moi
print(min)