numbers = [12, 5, 18, 7, 20, 3, 14, 9]

juft_sonlar = []
toq_sonlar = []

for number in numbers:
    if number % 2 == 0:
        juft_sonlar.append(number)
    else:
        toq_sonlar.append(number)

print("Juft sonlar:", juft_sonlar)
print("Toq sonlar:", toq_sonlar)
print("Juft sonlar soni:", len(juft_sonlar))
