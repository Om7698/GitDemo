class shape:
    def draw(self):
        print("Drawing a shape.")
class circle(shape):
    def draw(self):
        print("Drawing a circle.")
class reectangle(shape):
    def draw(self):
        print("Drawing a rectangle.")

o = circle()
o.draw()