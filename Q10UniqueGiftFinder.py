n=int(input())
codes=list(map(int, input().split()))
unique_codes=[]
for i in codes:
    if codes.count(i) == 1:
        unique_codes.append(i)
if unique_codes:
    print(" ".join(map(str, unique_codes)))
else:
    print(-1)
