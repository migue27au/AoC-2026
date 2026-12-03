from colorama import Fore, Back, Style, init
init(autoreset=True)

with open('day3.txt') as infile:
    forest_map = [line.strip() for line in infile.readlines()]


square_trees = []
diagonal_square_trees = []

def check_if_square_tree(tree_pos):
    for square in square_trees:
        for tree in square:
            if tree[0] == tree_pos[0] and tree[1] == tree_pos[1]:
                return True
    return False

def check_if_diagonal_square_tree(tree_pos):
    for square in diagonal_square_trees:
        for tree in square:
            if tree[0] == tree_pos[0] and tree[1] == tree_pos[1]:
                return True
    return False


def print_map(forest_map):
    for r_index, row in enumerate(forest_map):
        for c_index, cell in enumerate(row):
            if cell == "#":
                if check_if_square_tree((r_index, c_index)) and check_if_diagonal_square_tree((r_index, c_index)):
                    print(Fore.MAGENTA + cell, end="")
                elif check_if_square_tree((r_index, c_index)):
                    print(Fore.RED + cell, end="")
                elif check_if_diagonal_square_tree((r_index, c_index)):
                    print(Fore.CYAN + cell, end="")
                else:
                    print(Fore.GREEN + cell, end="")
            elif cell == ".":
                print(Fore.WHITE + cell, end="")
        print()

def find_trees_in_row(row, after_this_cell=0):
    tree_positions = []
    for index, cell in enumerate(row):
        if index >= after_this_cell and cell == "#":
            tree_positions.append(index)
    return tree_positions

def get_square_trees(tree_pos, forest_map):
    square_trees = []
    for tree_in_row in find_trees_in_row(forest_map[tree_pos[0]], tree_pos[1]+1):  # busco la posicion de los siguientes arboles en la fila
        next_tree_ahead_cells = tree_in_row-tree_pos[1]
        print(f"Next tree found {next_tree_ahead_cells} ahead. Checking if square...")
        if tree_pos[0]+next_tree_ahead_cells < len(forest_map) and tree_pos[1]+next_tree_ahead_cells < len(forest_map[0]):  # Compruebo si el cuadrado cabe en el bosque
            if (forest_map[tree_pos[0]+next_tree_ahead_cells][tree_pos[1]] == "#" and
                forest_map[tree_pos[0]+next_tree_ahead_cells][tree_pos[1]+next_tree_ahead_cells] == "#"):
                square_trees.append({(tree_pos[0],tree_pos[1]),
                                    (tree_pos[0]+next_tree_ahead_cells, tree_pos[1]),
                                    (tree_pos[0], tree_pos[1]+next_tree_ahead_cells),
                                    (tree_pos[0]+next_tree_ahead_cells, tree_pos[1]+next_tree_ahead_cells)
                                    })
    return square_trees

def get_diagonal_square_trees(tree_pos, forest_map):
    diagonal_square_trees = []

    cells_below = len(forest_map)-(tree_pos[0])
    cells_ahead = len(forest_map[0])-(tree_pos[1])
    
    for cell_below in range(1, cells_below):
        for cell_ahead in range(1, cells_ahead):

            # Compruebo si me paso de tamaño o me quedo corto
            if (tree_pos[0] + cell_below + cell_ahead) >= len(forest_map) or (tree_pos[1] + cell_ahead) >= len(forest_map[0]):  
                continue
            if (tree_pos[1] - cell_below) < 0:
                continue
            
            if forest_map[tree_pos[0]+cell_below][tree_pos[1]+cell_ahead] != "#":
                continue

            if forest_map[tree_pos[0] + cell_below + cell_ahead][tree_pos[1] + cell_ahead - cell_below] != "#":
                continue
            
            if forest_map[tree_pos[0] + cell_ahead][tree_pos[1] - cell_below] != "#":
                continue

            print(f"DIAGONAL SQUARE!: {  (tree_pos[0],tree_pos[1]),(tree_pos[0]+cell_below, tree_pos[1]+cell_ahead),(tree_pos[0] + cell_below + cell_ahead, tree_pos[1] + cell_ahead - cell_below),(tree_pos[0] + cell_ahead, tree_pos[1] - cell_below)}")
            diagonal_square_trees.append({  (tree_pos[0],tree_pos[1]),
                                            (tree_pos[0]+cell_below, tree_pos[1]+cell_ahead),
                                            (tree_pos[0] + cell_below + cell_ahead, tree_pos[1] + cell_ahead - cell_below),
                                            (tree_pos[0] + cell_ahead, tree_pos[1] - cell_below)
                                        })
    return diagonal_square_trees




print_map(forest_map)

for r_index, row in enumerate(forest_map):
    for c_index in find_trees_in_row(row):
        print(f"Found tree in {r_index} {c_index}")
        new_square_trees = get_square_trees((r_index, c_index), forest_map)
        if len(new_square_trees) > 0:
            square_trees.extend(new_square_trees)



print_map(forest_map)


for r_index, row in enumerate(forest_map):
    for c_index in find_trees_in_row(row):
        print(f"Found tree in {r_index} {c_index}")
        new_diagonal_square_trees = get_diagonal_square_trees((r_index, c_index), forest_map)
        if len(new_diagonal_square_trees) > 0:
            diagonal_square_trees.extend(new_diagonal_square_trees)
        

print_map(forest_map)

print(f"Total squares: {len(square_trees)}")
print(f"Total diagonal squares: {len(diagonal_square_trees)}")
print(f"Total: {len(square_trees+diagonal_square_trees)}")