def make_shirt(size, text):
  print(f"Размер футболки: {size}. Текст на футболке: {text}")


def get_formatted_name(first_name, last_name, middle_name = ''):
    
  if (middle_name):
    str = f"{first_name} {middle_name} {last_name}"
  else:
    str = f"{first_name} {last_name}"
  
  return str.title()

print(get_formatted_name('Russell', 'Rowe'))
print(get_formatted_name('russell', 'rowe', 'lee'))