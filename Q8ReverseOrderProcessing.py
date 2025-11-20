n=int(input())
ids=list(map(int, input().split()))
found=False
for i in range(n-1, -1, -1):
    if ids[i] % 5 == 0:
        print(ids[i], end=" ")
        found=True
if not found:
    print(-1)
    
    