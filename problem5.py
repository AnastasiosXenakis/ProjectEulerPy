lis1t = []

for i in range(0, 100000001, 20):
    if i % 19 == 0 and i % 18 == 0 and i % 17 == 0 and i % 13 == 0 and i % 11 == 0 and i % 7 == 0:
        lis1t.append(i)
print(lis1t)
