import random
from termcolor import colored

# --- UI pieces ---
UI_WALL = ["......"] * 4
UI_GHOST = [" .-.  ", "| OO| ", "|   | ", "'^^^' "]
UI_HERO = [" .--. ", "/ _.-'", "\\  '-.", " '--' "]
UI_EMPTY = ["      "] * 4
UI_PILL = ["      ", " .-.  ", " '-'  ", "      "]

# --- Colors ---
WALL_COLOR = "blue"
GHOST_COLOR = "red"
PACMAN_COLOR = "yellow"
PILL_COLOR = "grey"


def draw_board(game_map, hero_color=PACMAN_COLOR):
    for row in game_map:
        for piece in range(4):
            for point in row:
                if point == 'G':
                    print(colored(UI_GHOST[piece], GHOST_COLOR), end='')
                elif point in ['|', '-']:
                    print(colored(UI_WALL[piece], WALL_COLOR), end='')
                elif point == '@':
                    print(colored(UI_HERO[piece], hero_color), end='')
                elif point == '.':
                    print(UI_EMPTY[piece], end='')
                elif point == 'P':
                    print(colored(UI_PILL[piece], PILL_COLOR), end='')
            print()
    print()


def find_positions(game_map, symbol):
    return [
        [x, y]
        for x in range(len(game_map))
        for y in range(len(game_map[x]))
        if game_map[x][y] == symbol
    ]


def move_ghosts(game_map):
    new_map = game_map.copy()
    game_finished = False

    ghosts = find_positions(game_map, 'G')

    for ghost in ghosts:
        old_x, old_y = ghost
        directions = [
            [old_x, old_y + 1],   # right
            [old_x + 1, old_y],   # down
            [old_x, old_y - 1],   # left
            [old_x - 1, old_y]    # up
        ]
        random.shuffle(directions)
        for next_x, next_y in directions:
            if 0 <= next_x < len(game_map) and 0 <= next_y < len(game_map[0]):
                target = game_map[next_x][next_y]
                if target in ['|', '-', 'G']:
                    continue
                if target == '@':
                    game_finished = True
                # Update positions
                new_map[old_x] = new_map[old_x][:old_y] + "." + new_map[old_x][old_y + 1:]
                new_map[next_x] = new_map[next_x][:next_y] + "G" + new_map[next_x][next_y + 1:]
                break  # move only once
    return new_map, game_finished


def move_pacman(game_map, direction):
    pacman_pos = find_positions(game_map, '@')[0]
    x, y = pacman_pos
    next_x, next_y = x, y

    if direction == 'a':
        next_y -= 1
    elif direction == 'd':
        next_y += 1
    elif direction == 'w':
        next_x -= 1
    elif direction == 's':
        next_x += 1
    else:
        return game_map, False, False  # invalid move

    if not (0 <= next_x < len(game_map) and 0 <= next_y < len(game_map[0])):
        return game_map, False, False

    target = game_map[next_x][next_y]
    if target in ['|', '-']:
        return game_map, False, False
    if target == 'G':
        return game_map, True, False  # eaten by ghost

    new_map = game_map.copy()
    new_map[x] = new_map[x][:y] + "." + new_map[x][y + 1:]
    new_map[next_x] = new_map[next_x][:next_y] + "@" + new_map[next_x][next_y + 1:]

    win = sum(row.count('P') for row in new_map) == 0
    return new_map, win, False


def pacman_game(initial_map):
    game_map = initial_map.copy()
    game_finished = False
    win = False

    while not game_finished:
        draw_board(game_map)

        # Ghosts move
        game_map, game_finished = move_ghosts(game_map)
        if game_finished:
            break

        # Pacman move
        move = input("Move (w/a/s/d): ")
        game_map, win, ghost_hit = move_pacman(game_map, move)
        if ghost_hit or win:
            game_finished = True

    # Final Board
    final_color = "green" if win else "red"
    draw_board(game_map, hero_color=final_color)
    print("You win! :)" if win else "You lost! :/")


if __name__ == "__main__":
    game_map_data = [
        "|--------|",
        "|G..|..G.|",
        "|...PP...|",
        "|G....@|.|",
        "|...P..|.|",
        "|--------|"
    ]
    pacman_game(game_map_data)
