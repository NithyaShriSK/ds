# Create boundary
def create_boundary(x, y, w, h):
    return {'x': x, 'y': y, 'w': w, 'h': h}


# Check if point is inside boundary
def contains(boundary, point):
    return (boundary['x'] - boundary['w'] <= point[0] <= boundary['x'] + boundary['w'] and
            boundary['y'] - boundary['h'] <= point[1] <= boundary['y'] + boundary['h'])


# Create QuadTree
def create_quadtree(boundary, capacity):
    return {
        'boundary': boundary,
        'capacity': capacity,
        'points': [],
        'divided': False,
        'children': []
    }


# Subdivide
def subdivide(qt):
    x = qt['boundary']['x']
    y = qt['boundary']['y']
    w = qt['boundary']['w'] / 2
    h = qt['boundary']['h'] / 2

    qt['children'] = [
        create_quadtree(create_boundary(x-w, y-h, w, h), qt['capacity']),  # NW
        create_quadtree(create_boundary(x+w, y-h, w, h), qt['capacity']),  # NE
        create_quadtree(create_boundary(x-w, y+h, w, h), qt['capacity']),  # SW
        create_quadtree(create_boundary(x+w, y+h, w, h), qt['capacity'])   # SE
    ]

    qt['divided'] = True


# Insert point
def insert(qt, point):
    if not contains(qt['boundary'], point):
        return False

    if len(qt['points']) < qt['capacity']:
        qt['points'].append(point)
        return True
    else:
        if not qt['divided']:
            subdivide(qt)

        for child in qt['children']:
            if insert(child, point):
                return True

    return False


# Search point
def search(qt, point):
    if not contains(qt['boundary'], point):
        return False

    if point in qt['points']:
        return True

    if qt['divided']:
        for child in qt['children']:
            if search(child, point):
                return True

    return False


# ----------- MAIN PROGRAM -----------

boundary = create_boundary(0, 0, 10, 10)
qt = create_quadtree(boundary, 2)

cities = [(2,3), (5,5), (-3,-2), (7,8)]

for city in cities:
    insert(qt, city)

print("City (5,5) found:", search(qt, (5,5)))
print("City (1,1) found:", search(qt, (1,1)))