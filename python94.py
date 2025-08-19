class Myclass:
    def __init__(self):
        self.__privateVar = 100
    def __privMeth(self):
            print("This is a private method.")
    def publicMeth(self):
            print("I am Printing the private method",self.__privateVar)
            self.__privMeth()
obj = Myclass()
obj.publicMeth()

class comp:
      def __init__(self):
            self.__max=50000
      def sell(self):
            print("Selling price is", self.__max)
      def setmax(self, price):
            self.__max = price
c= comp()
c.sell()
c.__max=60000
c.sell()
c.setmax(35000)
c.sell()

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def show(self):
        return f"Point({self.x}, {self.y})"


p1 = Point(3, 4)
print(p1.show())