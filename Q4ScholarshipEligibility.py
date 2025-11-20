n=int(input())
count=0
for i in range(n):
    marks, attendance_percentage = map(int, input().split())
    if marks >= 75 and attendance_percentage >= 80:
        count += 1
print(count)

