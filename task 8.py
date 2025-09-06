def shifer_cezar(text):

    result = ""
    for char in text:
        if 'а' <= char <= 'я':  # Проверка на строчную букву русского алфавита
            new_ord = ord(char) + 3
            # Если сдвиг выходит за пределы 'я', "обернуться" к началу алфавита
            if new_ord > ord('я'):
                new_ord = ord('а') + (new_ord - ord('я') - 1)
            result += chr(new_ord)
        elif 'А' <= char <= 'Я':  # Проверка на заглавную букву русского алфавита
            new_ord = ord(char) + 3
            # Если сдвиг выходит за пределы 'Я', "обернуться" к началу алфавита
            if new_ord > ord('Я'):
                new_ord = ord('А') + (new_ord - ord('Я') - 1)
            result += chr(new_ord)
        else:
            # Небуквенные символы остаются без изменений
            result += char
    return result

# Пример использования
original_string = "Привет, мир! 13233."
shifered_str = shifer_cezar(original_string)
print(f"Оригинальная строка: {original_string}")
print(f"Зашифрованная строка: {shifered_str}")