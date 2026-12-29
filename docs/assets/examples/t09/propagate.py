# Приклад завершується винятком.
try:
    with open("file1.log") as file:
        read_data = file.read()
except FileNotFoundError as exc:
    print(f"Could not open file1.log. {exc}")
    raise
finally:
    print("Цей блок виконається завжди")
