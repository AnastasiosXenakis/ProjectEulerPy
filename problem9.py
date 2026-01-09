import numpy as np

# find pythgagorean triplet such that a + b + c = 1000

def find_pythagorean_triplet(total_sum):
    for a in range(1, total_sum):
        for b in range(a, total_sum - a):
            c = total_sum - a - b
            if a**2 + b**2 == c**2:
                return a, b, c
            
triplet = find_pythagorean_triplet(1000)
print(triplet)