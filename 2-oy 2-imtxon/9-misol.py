prices = [15000, 25000, 10000, 45000, 30000, 5000]

print("20000 dan yuqori narxlar:")
for price in prices:
    if price > 20000:
        print(price)

print("20000 dan past narxlar:")
for price in prices:
    if price < 20000:
        print(price)

print("Umumiy yig'indi:", sum(prices))
print("Eng qimmat mahsulot narxi:", max(prices))
