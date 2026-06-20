'''for i in range(5):
    for j in range(5):
        print("*", end=" ")
    print()'''
'''for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()'''
'''for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()'''
'''n = 1

for i in range(1, 6):
    for j in range(i):
        print(n, end=" ")
        n += 1
    print()'''
'''rows = 5

for i in range(rows):
    print(" " * (rows - i - 1), end="")
    print("* " * (i + 1))'''
num = int(input("Enter number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")
