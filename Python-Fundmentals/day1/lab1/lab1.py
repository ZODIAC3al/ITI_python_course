first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
print(last_name + " " + first_name)


n = int(input("Enter an integer n: "))
result = n + n*n + n*n*n
print(result)


print('''a string that you "don't" have to escape
This
is a ....... multi-line
heredoc string --------> example''')


import math
radius = 6
volume = (4/3) * math.pi * radius ** 3
print(volume)


base = float(input("Enter the base of the triangle: "))
height = float(input("Enter the height of the triangle: "))
area = 0.5 * base * height
print(area)


for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()
for i in range(4, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()


word = input("Enter a word: ")
print(word[::-1])


for i in range(7):
    if i != 3 and i != 6:
        print(i)


a, b = 0, 1
while a <= 50:
    print(a, end=" ")
    a, b = b, a + b


input_str = input("Enter a string: ")
letters = sum(c.isalpha() for c in input_str)
digits = sum(c.isdigit() for c in input_str)
print("Letters:", letters)
print("Digits:", digits)
