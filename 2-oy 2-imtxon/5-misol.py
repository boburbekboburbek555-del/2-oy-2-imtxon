fruits = ("Olma", "Banan", "Uzum", "Anor", "Olma")

print("Elementlar soni:", len(fruits))
print("Olma necha marta qatnashgan:", fruits.count("Olma"))
print("Uzum indeks(i):", fruits.index("Uzum"))
print("Birinchi 3 ta element:", fruits[:3])

for fruit in fruits:
    print(fruit)
