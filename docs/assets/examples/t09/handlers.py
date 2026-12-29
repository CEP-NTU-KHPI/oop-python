# Змінна d не визначена.
try:
    s = d / 0
    with open("file.log") as file:
        read_data = file.read()
except FileExistsError as exc:
    print("File couldn't be created. {}".format(exc))
except FileNotFoundError as exc:
    print("Could not open file.log. {}".format(exc))
except ZeroDivisionError as exc:
    print("Divide by 0. {}".format(exc))
except Exception as exc:
    print("Something wrong. {}".format(exc))
