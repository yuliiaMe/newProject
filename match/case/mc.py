
x = int(input("Введіть значення х:"))

match x:
    case 1:
        print('One')
    case 2:
        print('Two')
    case 3:
        print('Three')
    case _:
        print('Any num')


day = int(input("Введіть номер дня: "))

match day:
    case 1:
        print('Monday')
    case 2:
        print('Tuesday')
    case 3:
        print('Wednesday')
    case 4:
        print('Thursday')
    case 5:
        print('Friday')
    case 6:
        print('Saturday')
    case 7:
        print('Sunday')
    case _:
        print('Invalid input')


a = float(input("введіть значення змінної: "))
operation = input("введіть знак математичної операції: ")
b = float(input("введіть значення змінної: "))

match operation:
    case "+":
        print(f"{a} + {b} = {a+b}")
    case "-":
        print(f"{a} - {b} = {a-b}")
    case "*":
        print(f"{a} * {b} = {a*b}")
    case "/":
        print(f"{a} / {b} = {a/b}")
    case _:
        print("Invalid input")


month = input("Введіть номер місяця в римському форматі: \n")

match month:
    case "XII" | "I" | "II":
        print("Winter")
    case "III" | "IV" | "V":
        print("Spring")
    case "VI" | "VII" | "VIII":
        print("Summer")
    case "IX" | "X" | "XI":
        print("Autumn")
    case _:
        print("Invalid input")


x = int(input())
match x:
    case _ if x > 10:
        print(f"{x} is greater than 10")
    case _ if x < 10:
        print(f"{x} is less than 10")
    case _:
        print(f"{x} is equal to 10")