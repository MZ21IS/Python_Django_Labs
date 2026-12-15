groupmates = [
    {
        "name": "Максим",
        "surname": "Жиделев",
        "exams": ["Python", "Базы данных", "Web"],
        "marks": [5, 4, 5]
    },
    {
        "name": "Александр",
        "surname": "Иванов",
        "exams": ["Python", "Базы данных", "Web"],
        "marks": [4, 4, 3]
    },
    {
        "name": "Дмитрий",
        "surname": "Петров",
        "exams": ["Python", "Базы данных", "Web"],
        "marks": [5, 5, 4]
    },
    {
        "name": "Андрей",
        "surname": "Смирнов",
        "exams": ["Python", "Базы данных", "Web"],
        "marks": [3, 4, 3]
    },
    {
        "name": "Кирилл",
        "surname": "Соколов",
        "exams": ["Python", "Базы данных", "Web"],
        "marks": [4, 5, 5]
    },
    {
        "name": "Егор",
        "surname": "Кузнецов",
        "exams": ["Python", "Базы данных", "Web"],
        "marks": [3, 3, 4]
    }
]

def filter_students(avg_mark):
    res = []
    for student in groupmates:
        avg = sum(student["marks"]) / len(student["marks"])
        if avg >= avg_mark:
            res.append({
                "name": student["name"],
                "surname": student["surname"],
                "avg": avg
            })
    return res

user_input = input("Введите минимальный средний балл: ")

try:
    min_avg = float(user_input)
    if min_avg < 1 or min_avg > 5:
        print("Средний балл должен быть от 1 до 5.")
    else:
        students = filter_students(min_avg)
        print()
        print("Имя".ljust(15) + "Фамилия".ljust(20) + "Средний балл")
        print("-" * 45)
        for student in students:
            print(
                student["name"].ljust(15) +
                student["surname"].ljust(20) +
                str(round(student["avg"], 2))
            )
        if len(students) == 0:
            print("Студентов с таким средним баллом нет.")
except ValueError:
    print("Ошибка: необходимо ввести число.")