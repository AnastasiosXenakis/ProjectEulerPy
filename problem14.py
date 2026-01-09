#Veldig ueffektiv løsning, 45 sek å kjøre

n = 2 

def lengthcollatz(n):
    length = 1
    while n != 1:
        if n % 2 == 0:
            n = n / 2
        else:
            n = 3*n + 1
        length += 1
    return length

for i in range(2, 1000000):
    if lengthcollatz(i) > lengthcollatz(n):
        n = i
print(n)




