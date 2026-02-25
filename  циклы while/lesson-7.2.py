max_users = int(input("На сколько мест он хочет забронировать стол в ресторане? ").strip())

msg = "Стол готов" if max_users <= 8 else "Придется подождать"
print(msg)