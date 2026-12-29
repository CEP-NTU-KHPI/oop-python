txt = "Hello, world"
with open("myfile.txt", "w", encoding="utf-8") as fl:
    fl.write(txt + "\n")
    fl.write(txt[::-1] + "\n")
    fl.writelines([txt + "\n", txt])

with open("myfile.txt", "r", encoding="utf-8") as fl:
    text = fl.readlines()
    fl.seek(0)
    fl.readline()
    line = fl.readline().strip()
    ch = fl.read(5)

print("text:>  ", text)
print("line:>  ", line)
print("chars:> ", ch)
