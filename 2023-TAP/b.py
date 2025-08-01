N = int(input())


def maximum_number_of_tiles(board_size):
    board = [input().strip() for _ in range(board_size)]
    max_placementes = 0
    for row in board:
        tiles_in_current_board = 0
        i = 0
        while i < len(row) - 1:
            # consume two tiles
            if row[i] == "N" and row[i + 1] == "N":
                tiles_in_current_board += 1
                i += 2
            else:
                i += 1
        max_placementes += tiles_in_current_board

    return max_placementes


result = maximum_number_of_tiles(N)
print(result)
