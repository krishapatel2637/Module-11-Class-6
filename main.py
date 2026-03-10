from math import *
n = int(input("Enter a number:"))
for i in range(2, int(sqrt(n)) + 1):
    if(n % i == 0):
        print("Composite")
        break
else:
    print("Prime")