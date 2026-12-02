def uses_only(word, available):
  for i in word.lower():
    if i not in available.lower():
      return False
  return True

def uses_all(word, required):
  for i in required.lower():
    if i not in word.lower():
      return False
  return True
    

def check(word, available, required):
   if len(word) < 4:
     return False
   if not uses_all(word, required):
     return False
   if not uses_only(word, available):
     return False
   return True

def diem(word, available, required):
  if not check(word, available, required):
    return 0 
  if len(word) == 4:
    diem = 1
  if len(word) > 4:
    diem = len(word)
  if uses_all(word, available):
    diem = diem + 7
  return diem

available = input().lower()
required = input().lower()
n = int(input())
total = 0
for i in range(n):
    w = input()
    s = diem(w.lower(), available, required)
    total = total + s
    print(w, s)
print("Total:", total)