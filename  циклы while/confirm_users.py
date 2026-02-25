unconfirmed_users = [
    {"user_name": "Billy Burke", "age": 31},
    {"user_name": "Jeffery Conner", "age": 15},
    {"user_name": "Maud Schultz", "age": 25},
    {"user_name": "Eva Leonard", "age": 23},
    {"user_name": "Lillie Johnson", "age": 18},
]

confirm_users = []

while unconfirmed_users:
    current_user = unconfirmed_users.pop(0)

    if current_user["age"] >= 18:
        confirm_users.append(current_user)
        print(f"Пользователь {current_user["user_name"]} прошел проверку.")
    else:
        print(f"{current_user["user_name"]} не прошел проверку.")

if confirm_users:
    print(
        f"Пользователи которые прошли проверку: {", ".join(user["user_name"] for user in confirm_users)}"
    )
