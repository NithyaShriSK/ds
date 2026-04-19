
class Boundary:
    def __init__(self, x, y, w, h):
        self.x = x  
        self.y = y  
        self.w = w  
        self.h = h  

    def contains(self, point):
        return (self.x - self.w <= point[0] <= self.x + self.w and
                self.y - self.h <= point[1] <= self.y + self.h)



class QuadTree:
    def __init__(self, boundary, capacity):
        self.boundary = boundary
        self.capacity = capacity
        self.points = []
        self.divided = False

    def subdivide(self):
        x, y, w, h = self.boundary.x, self.boundary.y, self.boundary.w/2, self.boundary.h/2
        
        self.nw = QuadTree(Boundary(x-w, y-h, w, h), self.capacity)
        self.ne = QuadTree(Boundary(x+w, y-h, w, h), self.capacity)
        self.sw = QuadTree(Boundary(x-w, y+h, w, h), self.capacity)
        self.se = QuadTree(Boundary(x+w, y+h, w, h), self.capacity)
        
        self.divided = True

    def insert(self, point):
        if not self.boundary.contains(point):
            return False

        if len(self.points) < self.capacity:
            self.points.append(point)
            return True
        else:
            if not self.divided:
                self.subdivide()

            return (self.nw.insert(point) or
                    self.ne.insert(point) or
                    self.sw.insert(point) or
                    self.se.insert(point))

    def search(self, point):
        if not self.boundary.contains(point):
            return False

        if point in self.points:
            return True

        if self.divided:
            return (self.nw.search(point) or
                    self.ne.search(point) or
                    self.sw.search(point) or
                    self.se.search(point))

        return False



boundary = Boundary(0, 0, 10, 10)
qt = QuadTree(boundary, 2)

cities = [(2,3), (5,5), (-3,-2), (7,8)]

for city in cities:
    qt.insert(city)

print("City (5,5) found:", qt.search((5,5)))
print("City (1,1) found:", qt.search((1,1)))