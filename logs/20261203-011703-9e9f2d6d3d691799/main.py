def sum_of_digits(n: int) -> int:
   tong = 0
   for i in str(n):
     tong += int(i)
   return tong

n = int(input())
print(sum_of_digits(n))