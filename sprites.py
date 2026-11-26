def import_modules():
    import random
    global random


def make_sprites():
    global sprites
    sprites = [
        [[
            1, 1, 1,
            0, 1, 0
        ], [3, 2]],
        [[
            1, 0,
            1, 0,
            1, 0
        ], [2, 3]],
        [[
            1, 1,
            1, 1
        ], [2, 2]],
        [[
            0, 1,
            0, 1,
            1, 1
        ], [2, 3]],
        [[
            0, 1, 1,
            1, 1, 0
        ], [3, 2]],
        [[
            1, 1, 0,
            0, 1, 1
        ], [3, 2]]
    ]


def cord_into_numbers(cords, shape):
    half_way = cords[1] * sprites[shape][1][0]
    other_half = sprites[shape][1][0] - cords[0]
    spot = half_way - other_half
    spot -= 1
    return spot


def turn_sprites():
    global sprites
    current_shape = []
    what_shape = random.randint(0, 6)
    rotashoin = random.randint(0, 4)
    if rotashoin == 1 or rotashoin == 3:
        final_shape = [[], [sprites[what_shape]
                            [1][1], sprites[what_shape][1][0]]]
    else:
        final_shape = [[], [sprites[what_shape]
                            [1][0], sprites[what_shape][1][1]]]
    cords = [0, sprites[what_shape][1][1]]
    while rotashoin != 0:
        rotashoin -= 1
        while True:
            print(what_shape)
            print(rotashoin)
            if cords == [sprites[what_shape][1][0], 1]:
                break
            locatoin = cord_into_numbers(cords, what_shape)
            current_shape.append(sprites[what_shape][0][locatoin])
            if cords[1] - 1 > -1:
                cords[1] -= 1
            else:
                cords = [cords[0] + 1, sprites[what_shape][1][1]]
        final_shape[0] = current_shape
    return final_shape


def main_sprites():
    import_modules()
    make_sprites()
    hi = turn_sprites()
    print(hi)


main_sprites()
