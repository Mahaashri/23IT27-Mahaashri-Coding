#second largest number in array
arr = map(int, input().split())
a = list(arr)
a.sort()
count = 0
res = a[-2]

for i in range(len(a)):
    if a[i]==res:
        count+=1

if count>=2:
    print("-1")
else:
    print(res)    