# 8.13. Профиль. Начните с копии программы user_profile.py, приведенной в этом
# подразделе. Создайте собственный профиль с помощью вызова build_profile(),
# укажите имя, фамилию и три другие пары «ключ — значение» для вашего описания.

def build_profile(first_name, last_name, **user_info):
  """Создает словарь, содержащий информацию о пользователе."""
  user_info["first_name"] = first_name
  user_info["last_name"] = last_name
  
  return user_info

profile_1 = build_profile("John", "Smith", location="New York", field="Software Development", hobby="Hiking")
profile_2 = build_profile("Alice", "Johnson", location="Los Angeles", field="Graphic Design", hobby="Cooking")
profile_3 = build_profile("Bob", "Brown", location="Chicago", field="Marketing", hobby="Traveling")

print(profile_1)
print(profile_2)
print(profile_3)