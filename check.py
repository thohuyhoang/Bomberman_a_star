''' The Check function is an independent
# funciton that returns what is there
# at a specific position.'''

from board import Board


def checkboard(self, alpha, beta):
    ''' checks board for what's at position'''
    if alpha > 18 or beta > 18:
        return 'wall'

    if Board.board[(beta + 1) * 2 + 1][(alpha + 1) * 4 + 3] == "\033[93m"+'|'+"\033[0m":
        return 'brick'

    if Board.board[(beta + 1) * 2 + 1][(alpha + 1) * 4 + 3] == "\033[31m"+'E'+"\033[0m":
        return 'enemy'

    if Board.board[(beta + 1) * 2 + 1][(alpha + 1) * 4 + 3] == 'X':
        return 'wall'

    if Board.board[(beta + 1) * 2 + 1][(alpha + 1) * 4 + 3] == ' ':
        return 'empty'

    if Board.board[(beta + 1) * 2 + 1][(alpha + 1) * 4 + 3] == "\033[94m"+'B'+"\033[0m":
        return 'bomberman'

    if Board.board[(beta + 1) * 2 + 1][(alpha + 1) * 4 + 3] == ']':
        return 'bomb'

    if Board.board[(beta + 1) * 2 + 1][(alpha + 1) * 4 + 3] == 'e':
        return 'explosion'

    return 'lol'
