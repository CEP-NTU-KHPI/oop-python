str1 = "Hello"
str2 = "World"
print(str1, str2)
txt = str1 + ', ' + str2 + '!'
print(txt)
print(txt.replace('World', 'User'))
print(txt)
print(txt[0:], txt[-9::-1])
print(str1 * 3)
str1 += str2
print(str1)
print(str1.find("World"), str1.find("User"))
print("_".join(list("Hello")))
