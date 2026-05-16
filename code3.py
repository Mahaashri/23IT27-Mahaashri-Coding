#frequency count

str = input("")
str1 = str.lower()

lst = list(str1.split())

ans = lst[0]
count = 1


for i in range(1,len(lst)):
    if lst[i] == ans:
        count+=1
    else:
        continue
print(ans , count)
