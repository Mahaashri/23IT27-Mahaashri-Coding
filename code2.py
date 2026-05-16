#panlindrome

str = input("")
strr = str.lower()
str1 = strr.strip(" ")
rev = str1[::-1]
if str1 == rev:
    print("True")
else:
    print("False")
print(str1)
