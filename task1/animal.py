class Animal:
    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.age = age

    def make_sound(self):
        if self.species == "dog":
            print("Woof!")
        elif self.species == "cat":
            print("Meow!")
        elif self.species == "cow":
            print("Moo!")
        else:
            print("Some animal sound")