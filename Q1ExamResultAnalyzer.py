n=int(input())
marks=list(map(int, input().split()))
passed_count=0
failed_count=0
for i in marks:
    if i>=35:
        passed_count+=1
    else:
        failed_count+=1
print(passed_count, failed_count)