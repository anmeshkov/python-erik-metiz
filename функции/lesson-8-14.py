# 8.14. Автомобили. Напишите функцию для сохранения данных об автомобиле
# в словаре. Она всегда должна возвращать информацию о производителе и назва-
# нии модели, но при этом может получать произвольное количество именованных
# аргументов. Вызовите функцию с передачей обязательной информации и еще двух
# пар «имя — значение» (например, цвет и комплектация). Ваша функция должна
# работать для вызовов следующего вида:
# car = make_car('subaru', 'outback', color='blue', tow_package=True)
# Выведите возвращаемый словарь и убедитесь в том, что вся информация была
# сохранена правильно.


def make_car(car_manufacturer, car_model, **car_info):
  car_info["manufacturer"] = car_manufacturer
  car_info["model"] = car_model
  return car_info

car_1 = make_car("Subaru", "Outback", color="blue", tow_package=True)
car_2 = make_car("Toyota", "Camry", color="red", sunroof=True)
car_3 = make_car("Honda", "Civic", color="black", navigation_system=True)

print(car_1)
print(car_2)
print(car_3)