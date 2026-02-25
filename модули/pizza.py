def make_pizza(size, *toppings):
  """Выводит описание пиццы"""
  print(f"Вы заказали пиццу размером {size} см")
  if toppings:
    print("Вы выбрали следующие добавки:")
    for topping in toppings:
      print(f"\t- {topping}")
      