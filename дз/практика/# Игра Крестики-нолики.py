# Игра Крестики-нолики

board = ["1", "2", "3",
         "4", "5", "6",
         "7", "8", "9"]

# вывод поля
def show_board():

    print("-------------")
    print("|", board[0], "|", board[1], "|", board[2], "|")
    print("-------------")
    print("|", board[3], "|", board[4], "|", board[5], "|")
    print("-------------")
    print("|", board[6], "|", board[7], "|", board[8], "|")
    print("-------------")

# проверка победы
def check_win(player):

    wins = [(0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] == player:
            return True

    return False

print(" Игра Крестики-нолики ")

player = "X"

while True:

    show_board()

    move = int(input(f"Куда поставим {player}? "))

    # проверка клетки
    if board[move - 1] == "X" or board[move - 1] == "O":
        print("Клетка занята!")
        continue

    # ставим X или O
    board[move - 1] = player

    # проверка победителя
    if check_win(player):
        show_board()
        print(player, "выиграл!")
        break

    # смена игрока
    if player == "X":
        player = "O"
    else:
        player = "X"