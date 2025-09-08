board = {1: '1', 2: '2', 3: '3', 4: '4', 5: '5', 6: '6', 7: '7', 8: '8', 9: '9'}
win_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [1, 4, 7], [2, 5, 8], [3, 6, 9], [1, 5, 9], [3, 5, 7]]


def clear_screen():
    print('\n' * 5)


def print_board(board_dictionary):
    print(f"| {board_dictionary[1]} | {board_dictionary[2]} | {board_dictionary[3]} |\n"
          f"| {board_dictionary[4]} | {board_dictionary[5]} | {board_dictionary[6]} |\n"
          f"| {board_dictionary[7]} | {board_dictionary[8]} | {board_dictionary[9]} |\n")


def check_win(a_list, current_player):
    win = False
    check = False
    for w in win_list:
        if w[0] in a_list and w[1] in a_list and w[2] in a_list:
            check = True
        win = win or check
    if win:
        return [f"{current_player} wins!", False]
    return ["", True]


game_on = True
step = 0
x_list = []
o_list = []
choice = [1, 2, 3, 4, 5, 6, 7, 8, 9]

while game_on and step < 9:
    print_board(board)
    step += 1
    print(f'Step: {step}')
    if step % 2 == 0:
        while True:
            user_input = input(f"Player2's turn, choose a number among {choice}: ")
            user_input = int(user_input)
            if user_input in choice:
                break
            else:
                print("Invalid input. Please choose from the available options.")
        o_list.append(user_input)
        board[user_input] = "o"
        if step > 4:
            result = check_win(o_list, "Player2")
            print(result[0])
            game_on = result[1]
            if not game_on:
                break
    else:
        while True:
            user_input = input(f"Player1's turn, choose a number among {choice}: ")
            user_input = int(user_input)
            if user_input in choice:
                break
            else:
                print("Invalid input. Please choose from the available options.")
        x_list.append(user_input)
        board[user_input] = "x"
        if step > 4:
            result = check_win(x_list, "Player1")
            print(result[0])
            game_on = result[1]
            if not game_on:
                break
    choice.remove(user_input)

if step == 9 and game_on:
    print("It's a tie!")
    game_on = False
print_board(board)
