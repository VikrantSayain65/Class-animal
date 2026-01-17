from abc import ABC, abstractmethod
class Animal(ABC):
    def MOVE(self):
        pass
class Human(Animal):
    def MOVE(self):
        print("I can walk and run")
class Snake(Animal):
    def MOVE(self):
        print("I can crawl")
class Dog(Animal):
    def MOVE(self):
        print("I can bark")
class Lion(Animal):
    def MOVE(self):
        print("I can roar")

R = Human()
R.MOVE()

R = Snake()
R.MOVE()

R = Dog()
R.MOVE()

R = Lion()
R.MOVE()