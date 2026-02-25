# pizza_toppings = ["Пепперони", "Грибы", "Сыр моцарелла", "Оливки", "Болгарский перец", "Базилик"]
pizza_toppings = ["Пепперони", "Грибы", "Сыр моцарелла", "Оливки", "Болгарский перец", "Базилик"]
stop_toppings = ["грибы", "сыр моцарелла"]

if pizza_toppings:
  for topping in pizza_toppings:

    if topping.lower() in [t.lower() for t in stop_toppings]:
      print(f"Добавка {topping} закончилась")
    else:
      print(f"Вы выбрали добавку {topping}")
else:
  print("Вы выбрали пиццу без добавок.")

print("Готовим вашу пицу!")