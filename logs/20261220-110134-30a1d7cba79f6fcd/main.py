ds = input()
n = ds.strip("[]")
ds1 = n.split(",")
m = int(input())
dem = 0
for k in range(len(ds1)):
  ds1[k] = int(ds1[k])
for i in range(len(ds1)-1):
  for j in range(i+1,len(ds1)):
    if (sum(ds1[i:j]) % m) > dem:
      dem = (sum(ds1[i:j]) % m)
print(dem)
    
  
