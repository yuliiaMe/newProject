'''
for i in range(-5, 16, 2):
    print(i)
'''


'''
print("\n\n\n\n")

word = "some text"
for i in word:
    if i == 'm':
        print("ця літера є у слові")
'''

'''
i = 100
while i >= 10:
    print(i)
    i -= 10
'''

'''
work = True
while work:
    user_input = input("Enter word STOP: ")
    if user_input == "STOP":
        work = False
print("while loop is done")
'''

'''
for i in range(1, 11):
    if i % 2 == 0:
        continue
    if i == 7:
        break

    print(i)
'''

'''
for i in "Hello world":
    if i == 't':
        print("Done")
        break
else:
    print("Not found")
'''

'''
for i in range(1, 11):
    print(i)


N = int(input("Введіть число N: "))
total = 0

for i in range(1, N + 1):
    total += i
print("Сума:", total)


for i in range(1, 51):
    if i % 2 == 0:
        print(i)

tbl = int(input("Введіть число: "))

for i in range(1, 11):
    print(tbl, "*", i, "=", tbl * i)


N = int(input("Введіть число N: "))

factorial = 1
i = 1

while i <= N:
    factorial *= i
    i += 1

print(f"Факторіал числа {N} = {factorial}")

num = int(input("Введіть число: "))
ii = len(str(num))
print("Кількість цифр:", ii)
'''
'''
largest = None  # або можна поставити -∞

for i in range(5):
    num = int(input(f"Введіть число {i+1}: "))
    if largest is None or num > largest:
        largest = num

print("Найбільше число:", largest)
'''


a = 6
b = int(input("Enter a number: "))

while b != a:
    b = int(input("Enter another number: "))

print("Well done")