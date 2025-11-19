# Список студентов с данными: имя, фамилия, экзамены и оценки
groupmates = [
    {
        "name": "Евгений",
        "surname": "Иванов",
        "exams": ["Физика", "ЭЭиС", "Web"],
        "marks": [5, 3, 5]
    },
    {
        "name": "Алексей",
        "surname": "Петров",
        "exams": ["История", "АиГ", "КТП"],
        "marks": [4, 4, 4]
    },
    {
        "name": "Кирилл",
        "surname": "Васин",
        "exams": ["ОБЖ", "ИС", "КТП"],
        "marks": [4, 4, 5]
    },
    {
        "name": "Роман",
        "surname": "Доманов",
        "exams": ["История", "ИС", "КТП"],
        "marks": [2, 3, 2]
    },
    {
        "name": "Василий",
        "surname": "Смирнов",
        "exams": ["Физика", "ИС", "КТП"],
        "marks": [5, 3, 4]
    },
    {
        "name": "Антон",
        "surname": "Соловьев",
        "exams": ["ОБЖ", "ИС", "КТП"],
        "marks": [3, 4, 3]
    }
]

# Функция для красивого вывода списка студентов
def print_students(students):
    # Заголовок таблицы с выравниванием
    print("Имя".ljust(15), "Фамилия".ljust(10), "Экзамены".ljust(30), "Оценки".ljust(20))
    # Проходим по каждому студенту и выводим его данные
    for student in students:
        print(
            student["name"].ljust(15),
            student["surname"].ljust(10),
            str(student["exams"]).ljust(30),
            str(student["marks"]).ljust(20)
        )

# Функция фильтрации студентов по среднему баллу
def filter_students_by_average(students, min_avg):
    filtered = []  # Список студентов, прошедших фильтр
    for student in students:
        avg = sum(student["marks"]) / len(student["marks"])  # Считаем средний балл
        if avg >= min_avg:  # Если средний балл >= заданного — добавляем в результат
            filtered.append(student)
    return filtered

# Основной блок программы
if __name__ == "__main__":
    # Спрашиваем у пользователя минимальный средний балл
    min_avg = float(input("Введите минимальный средний балл: "))
    # Фильтруем студентов
    result = filter_students_by_average(groupmates, min_avg)
    # Выводим результат
    print("\nСтуденты с баллом выше или равным", min_avg, ":")
    print_students(result)