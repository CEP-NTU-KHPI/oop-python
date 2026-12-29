dd = {1: "one", 2: "two", 3: "three", 4: "four"}
print(dd)
print(dd[1], dd[4])
print(dd.keys())
print(dd.values())
dd["1"] = "ONE"
print(dd)
dd[1] = "ONE_ONE"
print(dd)
print(dd.get(8, "not available"))
print(dd.get(3, "not available"))
dd.update({8: "eight"})
print(dd)
dd.update({4: "eight"})
print(dd)
