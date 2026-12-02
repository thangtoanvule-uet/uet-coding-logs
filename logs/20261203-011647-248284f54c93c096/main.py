def is_prime_number(x:int) -> bool:
   if x < 2:
     return False 
   uoc = 0
   i = 1
   while i <= x:
     if x % i == 0:
       uoc += 1
     i += 1

   if uoc == 2:
     return True 
   else:
     return False
      
      
     

x = int(input())
print(is_prime_number(x))