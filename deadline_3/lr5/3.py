class Animal:
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        print("животное издает звук")


class Dog(Animal):
    def make_sound(self):
        print("гав!")


class Cat(Animal):
    def make_sound(self):
        print("мяу!")


def animal_chorus(animals):
    for animal in animals:
        animal.make_sound()


animals = [Dog("Sharik"), Cat("Matroskin")]
animal_chorus(animals)