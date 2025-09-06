while True:
    word = input("Please, inter the number or stop")
    if word.lower() == "стоп":
        break
try:
    number = float(word)
    print(f"You inter number:{(number)}")
except ValueError:
    print("Error, please inter number or стоп")