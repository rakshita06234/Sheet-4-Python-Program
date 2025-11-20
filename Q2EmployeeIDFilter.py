n=int(input())  
id=list(map(int, input().split()))
even_id = [] 
for i in id:
    if i % 2 == 0: 
        even_id.append(str(i))  
if even_id:
    print(" ".join(even_id))
else:
    print(-1)