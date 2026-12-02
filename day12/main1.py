with open('test_input_1.txt') as input_file:
    contents = input_file.read().split('\n\n')
    raw_shapes = contents[:-1]
    raw_grids = contents[-1].split('\n')
    shapes = []
    grids = []

    for raw_grid in raw_grids:
        dimensions, presents_required_string = raw_grid.split(':')
        width, height = dimensions.split('x')
        presents_required_indices = [int(i) for i in presents_required_string.split(' ') if i]
        grids.append({
            'width': int(width),
            'height': int(height),
            'presents_required': presents_required_indices
        })

    for raw_shape in raw_shapes:
        shapes.append(raw_shape.split('\n')[1:])


for shape in shapes:
    print(shape)
    print()

print('---')

for grid in grids:
    print(grid)
    print()


def get_offsets_from_shape(shape):
    offsets = []
    for j, row in enumerate(shape):
        for i, value in enumerate(row):
            if value == '#':
                offsets.append((j, i))
    return offsets


def create_empty_grid(width, height):
    return [['.' for _ in range(width)] for _ in range(height)]


def print_grid(grid) -> None:
    for row in grid:
        print(''.join(row))


def plot_shape_on_grid(shape, grid, starting_position: tuple[int, int]):
    new_grid = create_empty_grid(len(grid[0]), len(grid))
    new_coords = [(offset[0] + starting_position[0], offset[1] + starting_position[1]) for offset in shape]
    for coord in new_coords:
        if (0 <= coord[0] < len(grid)) and (0 <= coord[1] < len(grid[0])):
            new_grid[coord[0]][coord[1]] = 'x'
    return new_grid


def shape_can_fit_on_grid(shape, grid, starting_position: tuple[int, int]):
    new_coords = [(offset[0] + starting_position[0], offset[1] + starting_position[1]) for offset in shape]
    for coord in new_coords:
        if not ((0 <= coord[0] < len(grid)) and (0 <= coord[1] < len(grid[0]))):
            return False
        if grid[coord[0]][coord[1]] == 'x':
            return False
    return True


test_shape = get_offsets_from_shape(shapes[4])

required_shape_offsets = []
for i, number in enumerate(grids[0]['presents_required']):
    if number > 0:
        for j in range(number):
            required_shape_offsets.append(get_offsets_from_shape(shapes[i]))


grid = create_empty_grid(4, 4)
for offsets in required_shape_offsets:
    if shape_can_fit_on_grid(offsets, grid, (0, 0)):
        print("Can Fit")
        grid = plot_shape_on_grid(offsets, grid, (0, 0))
    else:
        print("Can't Fit")

print_grid(grid)


# TODO: 
# Rotate shapes -> store every valid grid with every valid rotation of a shape
# refactor co-ordinates, choose better names for grid specs, grids, shapes, offsets