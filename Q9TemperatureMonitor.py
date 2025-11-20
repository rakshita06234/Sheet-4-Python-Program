n=int(input())
temps=list(map(int, input().split()))
avg=sum(temps)/n
count=0
for temp in temps:
    if temp > avg:
        count+=1
print(count)