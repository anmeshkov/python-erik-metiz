pizza_toppings = []

flag = True
while flag:
  print("Для выхода введите 'q'")
  topping = input("Введите начинки для пиццы: ").strip()
  
  if (topping.lower() == 'q'):
    flag = False
  else:
    pizza_toppings.append(topping)
    
if (pizza_toppings):
  print(f"Вы заказали пиццу со следующими начинками {", ".join(pizza_toppings)}")
else:
  print("Вы заказали пиццу без начинок!")