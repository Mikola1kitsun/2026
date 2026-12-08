
users = {
    "ivan": {
        "password": "1234",
        "grades": [10, 8, 12, 5, 3, 4, 9]
    },
    "petro": {
        "password": "5678",
        "grades": [7, 11, 6, 2, 4, 10]
    },
    "olena": {
        "password": "1111",
        "grades": [12, 12, 9, 8, 3, 5]
    },
    "maria": {
        "password": "2222",
        "grades": [4, 3, 2, 7, 10, 11]
    }
}

print("=== ЕЛЕКТРОННИЙ ЖУРНАЛ ===")

login = input("Введіть логін: ")
password = input("Введіть пароль: ")

if login in users and users[login]["password"] == password:

    grades = users[login]["grades"]

    print("\nВхід успішний!")
    print("Ваші оцінки:", grades)

    satisfactory = 0
    unsatisfactory = 0

    for grade in grades:
        if 5 <= grade <= 12:
            satisfactory += 1
        elif 1 <= grade <= 4:
            unsatisfactory += 1

    print("\nКількість задовільних оцінок:", satisfactory)
    print("Кількість незадовільних оцінок:", unsatisfactory)

else:
    print("\nПомилка! Неправильний логін або пароль.")
