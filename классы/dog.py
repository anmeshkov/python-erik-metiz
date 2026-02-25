class Dog:
  """Простая модель собаки"""
  
  def __init__(self, name, age):
    self.name = name
    self.age = age
    
  def sit(self):
    """Имитирует, как собака садится по команде."""
    print(f"{self.name} is now sitting.")
    
  def roll_over(self):
    """Имитирует, как собака перекатывается по команде."""
    print(f"{self.name} rolled over!")
    

my_dog = Dog("Pushok", 6)
my_dog.sit()
my_dog.roll_over()

print(my_dog.name)
print(my_dog.age)