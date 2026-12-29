try:
    print("try: генеруємо виняток.")
    raise RuntimeWarning
except Exception as err:
    print("except: перший обробник – ", err.__class__)
    print("except: повторне підняття винятку.")
    raise
else:
    print("else: винятків не було.")
finally:
    print("finally: цей блок виконається завжди")
