from collections import namedtuple


Point = namedtuple('Point', 'x y')


def get_coords_of_trees(map_of_trees: list[str]) -> list[Point]:
    CHRISTMAS_TREE = '#'
    height = len(map_of_trees)
    width = len(map_of_trees[0])
    return [
        Point(x, y)
            for y in range(height) 
            for x in range(width)
            if map_of_trees[y][x] == CHRISTMAS_TREE
        ]


def get_other_corners(first_two_corners: tuple[Point, Point]) -> tuple[Point, Point]:
    point1 = first_two_corners[0]
    point2 = first_two_corners[1]

    delta_y = point2.y - point1.y
    delta_x = point2.x - point1.x

    point3 = Point(point1.x + delta_y, point1.y - delta_x)
    point4 = Point(point2.x + delta_y, point2.y - delta_x)

    return (point3, point4)


def get_number_of_squares(tree_locations: list[Point]):
    squares = {}
    for point1 in tree_locations:
        for point2 in tree_locations:
            if point1 == point2:
                continue
            
            point3, point4 = get_other_corners((point1, point2))
            
            if not (point3 in tree_locations and point4 in tree_locations):
                continue
            
            square = (point1, point2, point3, point4)
            squares.add(tuple(sorted(square)))

    return len(squares)


with open('input.txt') as input_file:
    map_of_trees = input_file.read().split('\n')


map_of_trees = '''#####
#####
#####
#####
#####'''.split('\n')


tree_locations = get_coords_of_trees(map_of_trees)
print(get_number_of_squares(tree_locations))