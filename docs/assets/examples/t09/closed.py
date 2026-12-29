# Приклад завершується винятком.
try:
    with open("file.log", "w") as file:
        file.write("useful info")
except FileNotFoundError as exc:
    print("Could not open file.log. {}"
        .format(exc))
else:
    print("Виняткової ситуації не виникло.")
    try:
        file.write("test data")
    except OSError as exc:
        print("Cannot write to file")
