current_users = [
    "Olive",
    "Gary",
    "Ivan",
    "Lura",
    "Vera",
    "Bertha",
    "James",
    "Antonio",
    "Cole",
    "Hallie",
]

new_users = [
    "Francis",
    "Bertha",
    "Rhoda",
    "Leonard",
    "BERTHA",
]

if new_users:
    if current_users:
        # нормализуем список
        current_users_lower = [user.lower() for user in current_users]

        for el in new_users:
            if el.lower() in current_users_lower:
                print("пользователь должен выбрать новое имя")
            else:
                print("имя доступно")
else:
    print("Список пользователей пуст!")

