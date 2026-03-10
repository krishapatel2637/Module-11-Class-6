from math import *
n = int(input("Enter a number:"))
prime = []
for i in range(2, n+1):
    for j in range(2, int(sqrt(i)) + 1):
        if(i%j == 0):
            break
    else:
        prime.append(i)
print(prime)