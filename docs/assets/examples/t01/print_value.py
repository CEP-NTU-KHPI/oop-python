n = input('Enter n: ')
print(n)
print("n = ", n)
print("n = {}".format(n))
print(f"n = {n}")
print("n = {n}, n^2 = {n*n}")
# Очікуємо TypeError, бо обидва операнди є рядками.
print(f"n = {n}, n^2 = {n*n}")
