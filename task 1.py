class Student:
    def __init__(self, name, group, grades):
        self.name = name
        self.group = group
        self.grades = grades

    def average_grade(self):
        return sum(self.grades) / len(self.grades)

    def is_excellent(self):
        return self.average_grade() >= 4.5


def main():
    students = []
    try:
        with open('students.txt', 'r', encoding='utf-8') as file:
            for line in file:
                parts = line.strip().split(';')
                if len(parts) < 3:
                    continue
                name, group, grades_str = parts
                grades = list(map(int, grades_str.split(',')))
                students.append(Student(name, group, grades))
    except FileNotFoundError:
        print("Файла нема")
        return

# отличники
    try:
        with open('excellent_students.txt', 'w', encoding='utf-8') as file:
            for student in students:
                if student.is_excellent():
                    file.write(f"{student.name} - {student.group}\n")
    except IOError:
        print("Ошибка записи в файл")
        return

# Средний балл
    group_avg = {}
    for student in students:
        if student.group not in group_avg:
            group_avg[student.group] = []
        group_avg[student.group].append(student.average_grade())

# Вывод статистики по группам
    print("Средний балл по группам:")
    for group, grades in group_avg.items():
        avg = sum(grades) / len(grades)
        print(f"Группа {group}: {avg:.2f}")


if __name__ == "__main__":
    main()