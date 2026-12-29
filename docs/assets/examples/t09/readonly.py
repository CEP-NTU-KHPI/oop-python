import io

# Підготуйте порожній файл file3.log.
f = open("file3.log", "r")
try:
    f.write("write info in log.")
except io.UnsupportedOperation as exc:
    print(f"Cannot write to file. {exc}")
else:
    print("Виняткової ситуації не виникло.")
finally:
    print("Звільнення ресурсів.")
    f.close()
