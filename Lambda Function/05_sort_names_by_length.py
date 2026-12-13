# Intermediate: sort strings according to their length using key=lambda
names = ["Harsh", "Swaraj", "Om", "Pravin", "Aarav"]

sorted_names = sorted(names, key=lambda name: len(name))
print("Names sorted by length:", sorted_names)
