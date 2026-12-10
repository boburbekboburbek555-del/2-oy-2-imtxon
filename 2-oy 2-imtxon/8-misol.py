text = input("Matn kiriting: ")

a_soni = 0
for harf in text:
    if harf.lower() == "a":
        a_soni += 1

print("Belgilar soni:", len(text))
print("a harfi qatnashgan soni:", a_soni)
print("Katta harflarda:", text.upper())
print("Teskari tartibda:", text[::-1])
