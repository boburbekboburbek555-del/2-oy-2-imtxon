students = (
    ("Ali", 85),
    ("Vali", 55),
    ("Sami", 92),
    ("Karim", 68),
    ("Anvar", 75),
)

imtihondan_otganlar_soni = 0
ballar_yigindisi = 0

for ism, ball in students:
    print(ism, ball)
    ballar_yigindisi += ball

    if ball >= 70:
        print(ism, "Imtihondan o'tdi")
        imtihondan_otganlar_soni += 1
    else:
        print(ism, "Imtihondan o'tmadi")

print("Imtihondan o'tgan talabalar soni:", imtihondan_otganlar_soni)
print("O'rtacha ball:", ballar_yigindisi / len(students))
