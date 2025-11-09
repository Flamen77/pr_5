from animal import Animal
from rectangle import Rectangle

animal1 = Animal("Max", "dog", 3)
animal2 = Animal("Murka", "cat", 2)

animal1.make_sound()
animal2.make_sound()

rect1 = Rectangle(5, 10)
rect2 = Rectangle(3, 7)

print(rect1.calculate_area())
print(rect2.calculate_area())