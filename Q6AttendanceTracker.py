n=int(input())
attendance=list(map(int, input().split()))
max_absences=0
current_absences=0
for status in attendance:
    if status == 0:
        current_absences += 1
        max_absences = max(max_absences, current_absences)
    else:
        current_absences = 0
print(max_absences)