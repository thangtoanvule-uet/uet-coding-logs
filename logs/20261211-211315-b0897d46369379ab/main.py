name = input()
sinh_nhat = input().split("-")
current_year = int(input())
tuoi = current_year - int(sinh_nhat[2])
if tuoi < 0:
  print(f"Calculated age is negative ({tuoi})!")
else:
  kq = {"name": name, "age": tuoi}
  print(kq)