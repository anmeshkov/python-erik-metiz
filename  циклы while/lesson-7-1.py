def carsharping():
  info = {}
  
  info["user_name"] = input("Добрый день! Введите ваше имя: ").strip()
  
  msg = "Какую машину вы хотели бы взять напрокат? "
  info["car"] = input(msg).strip()
  
  return info

user_1 = carsharping()
print(f"{user_1["user_name"].title()}, посмотрим, можете ли вы взять на прокат {user_1["car"].title()}»")