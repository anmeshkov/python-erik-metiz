user_1 = {
    "first_name": "Amanda",
    "last_name": "Bryan",
    "age": 32,
    "city": "California",
    "email": "fek@gezupoz.sh",
}

user_2 = {
    "first_name": "John",
    "last_name": "Doe",
    "age": 28,
    "city": "New York",
    "email": "john.doe@example.com",
}

user_3 = {
    "first_name": "Jane",
    "last_name": "Smith",
    "age": 25,
    "city": "Los Angeles",
    "email": "jane.smith@example.com",
}

user_4 = {
    "first_name": "Max",
    "last_name": "Blair",
    "age": 32,
    "city": "Moscow",
    "email": "max.blair@example.com",
}

users_list = [user_1, user_2, user_3, user_4]

if users_list:
    for user in users_list:
        print(f"Hello {user["first_name"].title()} {user["last_name"].title()}!")
        print(f"age: {user["age"]} \ncity: {user["city"].title()} \nemail: {user["email"]}\n")