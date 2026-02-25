users = [
  "Augusta",
  "Peter",
  "Helen",
  "Claudia",
  "Admin",
  "Alexander",
  "Christopher"
]

admin_list = ['Admin']

if users:
  for user in users:
    if user.lower() in [adm.lower() for adm in admin_list]:
      print(f'Здравствуйте, {user}, хотите просмотреть отчет о состоянии дел?')
    else:
      print(f'Привет, {user}, спасибо, что авторизовался в системе')
else:
  print('Нам нужно добавить несколько пользователей!')