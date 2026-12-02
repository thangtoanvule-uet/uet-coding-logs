def index_of_k(arr, k) -> int:
    thu_tu = 1
    for i in arr:
      if i == k:
        return thu_tu
      thu_tu += 1
    return -1
      
if __name__ ==  "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print (index_of_k(arr, k))