import os
import time

board = {1: '1', 2: '2', 3: '3', 4: '4', 5: '5', 6: '6', 7: '7', 8: '8', 9: '9'}
win_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [1, 4, 7], [2, 5, 8], [3, 6, 9], [1, 5, 9], [3, 5, 7]]


def clear_screen():
    print('\n'*100)

def print_board(board_dictionary):
    clear_screen()
    print(f"| {board_dictionary[1]} | {board_dictionary[2]} | {board_dictionary[3]} |\n"
          f"| {board_dictionary[4]} | {board_dictionary[5]} | {board_dictionary[6]} |\n"
          f"| {board_dictionary[7]} | {board_dictionary[8]} | {board_dictionary[9]} |\n")
    time.sleep(2)

game_on = True
step = 0
x_list = []
o_list = []
choice = [1, 2, 3, 4, 5, 6, 7, 8, 9]

while game_on:
    print_board(board)

