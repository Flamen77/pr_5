from vehicle import Vehicle, Car, Motorcycle, Bicycle

car = Car("Toyota", "Camry", 2022, "бензин")
motorcycle = Motorcycle("Honda", "CBR", 2021, 600)
bicycle = Bicycle("Trek", "FX", 2023, 21)

print(car.display_info())
print(motorcycle.display_info())
print(bicycle.display_info())

print(car.start_engine())
print(motorcycle.wheelie())
print(bicycle.ring_bell())

vehicles = [car, motorcycle, bicycle]

for vehicle in vehicles:
    print(vehicle.display_info())