
    


# Q2. Create a class Rectangle with width and height.
#     Add methods:
#     - area()      → returns width x height
#     - perimeter() → returns 2 x (width + height)



class Rectangle:
    def __init__(self, width , height):
        self.width=width
        self.height=height
    def area(self):
        return self.width * self.height
    def perimeter(self):
        return 2 * ( self.width + self.height)


r1=Rectangle(2,3)
a=r1.area()
b=r1.perimeter()
print(f"Area is {a} and Perimeter is {b}")