from datetime import date

name = input("Hi, what is your name?")
birthdate_input = input("Введите дату рождения (ГГГГ-ММ-ДД):")
today = date.today()
birth_year, birth_month, birth_day = map(int, birthdate_input.split('-'))

birthdate = date(birth_year, birth_month, birth_day)

age = today.year - birthdate.year - ((today.month, today.day) < (birthdate.month, birthdate.day))

print(f"Вам {age} лет.")