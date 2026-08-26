
# Create a class Student with name (public) and marks (private).
# Add:
# - get_marks() → returns marks
# - set_marks(marks) → updates only if marks is between 0 and 100
#                      else print "Invalid marks!"
# - display() → prints name and marks


class Student:
    def __init__(self, name, mark):
        self.name=name
        self.__mark=mark
    def get_marks(self):
        return self.__mark
    def set_mark(self, new_mark):
        if 0<new_mark<=100:
            self.__mark=new_mark
            print("mark updated")
        else:
            print("invalid marks")
    def display(self):
        print(f"{self.name} -{self.__mark}")

s1=Student("rahul", 55)
print(s1.get_marks())
s1.set_mark(43)
s1.display()


