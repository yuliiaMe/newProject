'''
n = input("Enter name:")

if len(n) > 3:
    print(n)
else:
    print("error")
'''


'''
# Якщо довжина більше 4 символів - вивести, якщо = 4 - помилка, якщо менше 4 - попросити ввести к-сть символів якої бракує до 5

n = input("Enter name:")

if len(n) > 4:
    print(n)
elif len(n) == 4:
    print("error")
else:
    x = 5 - len(n)
    m = input(f"Enter {x} symbols:\n")
    print(n + m)

    # (5 + 10) * 2
'''
























