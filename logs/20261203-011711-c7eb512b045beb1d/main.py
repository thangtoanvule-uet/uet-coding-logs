def fib(n: int) -> int:
    a = 0
    b = 1
    thu = 0
    while thu < n:
      a, b = b,a+b
      thu +=1
    return a

n = int(input())
print(fib(n))