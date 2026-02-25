while True:
  try:
      user_age = int(input("Введите ваш возраст: "))
  except ValueError:
      print("Введите число от 1 до 150.")
      continue
  
  if user_age > 0 and user_age <= 150:
    price = 0

    if user_age <= 14:
      price = 100
    elif user_age <= 20:
      price = 200
    elif user_age <= 45:
      price = 400
    elif user_age <= 65:
      price = 200
    
    print(f"Стоимость вашего билета: {price} руб.")
  else:
    print("Ваш возраст должен быть в диапазоне от 1 до 150.")