notFinished = True

while notFinished:
    age = input("Введите ваш возраст ('q' - для выхода): ")

    if age.lower() == "q":
        notFinished = False
    else:
        age = int(age)

        ticket_price = 0
        if age >= 0 and age < 3:
            ticket_price = 0
        elif age >= 3 and age < 12:
            ticket_price = 12
        elif age > 12:
            ticket_price = 15

        print(f"Стоимость вашего билета в кино: {ticket_price}$")
