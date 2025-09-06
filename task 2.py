def check():
    num = int(input("Введите число: "))
    if num % 10 == 0:
        print(f"Число {num} кратно 5 и 10")
    elif num % 5 == 0:
        print(f"Число {num} кратно 5, но не кратно 10")
    else:
        print(f"Число {num} не кратно 10 и 5")

check()