def factorial(n: int) -> int:
   if n == 0:
     return 1
   i = 1
   giai_thua = 1
   while i <= n:
     giai_thua *= i
     i += 1
   return giai_thua
   
n = int(input())
print(factorial(n))