ds = list(map(int, input().split()))
n = len(ds)
dp = [1] * n
truoc = [-1] * n
for i in range(n):
  for j in range(i):
    if ds[j] <= ds[i] and dp[j] + 1 >= dp[i]:
      dp[i] = dp[j] + 1
      truoc[i] = j
max_day = max(dp)
so = dp.index(max_day)

kq = []
while so != -1:
  kq.append(ds[so])
  so = truoc[so]
kq.reverse()
print(*kq)