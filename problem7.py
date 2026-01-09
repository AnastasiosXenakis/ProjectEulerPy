n = 1
primes = []
def isprime(n):
    if n <= 1:
        return False
    
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True   

while len(primes) < 10001:
    n += 1
    if isprime(n) == True:
            primes.append(n)

print(max(primes))



# Versjon for problem 10
#for i in range(1, 2000000):
#   n += 1
#   if isprime(n) == True:
#           primes.append(n)
#print(sum(primes))