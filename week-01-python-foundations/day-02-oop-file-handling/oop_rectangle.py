class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width
        pass

    def perimeter(self):
        return 2 * ( self.length + self.width)
        pass


# Test:
r = Rectangle(5, 3)
print(r.area())       
print(r.perimeter())  