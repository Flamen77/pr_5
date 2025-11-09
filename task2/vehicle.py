class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        return f"Це {self.make} {self.model} {self.year} року виробництва."

class Car(Vehicle):
    def __init__(self, make, model, year, fuel_type):
        super().__init__(make, model, year)
        self.fuel_type = fuel_type

    def start_engine(self):
        return "Двигун автомобіля запущено"

    def display_info(self):
        return f"Автомобіль {self.make} {self.model} {self.year} року, тип палива: {self.fuel_type}"

class Motorcycle(Vehicle):
    def __init__(self, make, model, year, engine_cc):
        super().__init__(make, model, year)
        self.engine_cc = engine_cc

    def wheelie(self):
        return "Мотоцикл робить вілі"

    def display_info(self):
        return f"Мотоцикл {self.make} {self.model} {self.year} року, об'єм двигуна: {self.engine_cc}cc"

class Bicycle(Vehicle):
    def __init__(self, make, model, year, gears):
        super().__init__(make, model, year)
        self.gears = gears

    def ring_bell(self):
        return "Дзень-дзень"

    def display_info(self):
        return f"Велосипед {self.make} {self.model} {self.year} року, кількість передач: {self.gears}"