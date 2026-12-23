'''The Bomberman class

 The Bomberman class has all the
  variables and functionality of
 Bomberman, this includes the generation,
 movement and bomb planting.
 This inherits Enemy and Bomb.'''

import signal

import torch
import algo_A_star
from enemy import Enemy
from board import Board
from features import extract_features
from getch import _getChUnix as getChar
from check import checkboard
from alarmexception import AlarmException
from bomb import Bomb
from manage import Manage
import time


class Bomberman(Enemy, Bomb):
    '''main bomberman class'''
    # Coordinates of Bomberman
    bombera = 0
    bomberb = 0

    # Function for the gerneration of Bomberman
    def generatebomberman(self):
        '''generates bomberman'''
        for j in range(0, 4):
            Board.board[2][4 + j] = "\033[94m"+'B'+"\033[0m"
            Board.board[3][4 + j] = "\033[94m"+'B'+"\033[0m"

    # Function for the motion of bomberman as per user input
    def movebomberman(self):
        ''' moves bomberman'''
        def alarmhandler(signum, frame):
            ''' input method '''
            raise AlarmException

        def user_input(timeout=0.1):
            ''' input method '''
            signal.signal(signal.SIGALRM, alarmhandler)
            signal.setitimer(signal.ITIMER_REAL, timeout)
            try:
                text = getChar()()
                signal.alarm(0)
                return text
            except AlarmException:
                pass
            signal.signal(signal.SIGALRM, signal.SIG_IGN)
            return ''

        char = user_input()

        # Pressing 'i' is a cheat code, that adds extra life.
        if char == 'i':
            Manage.lives += 1

        # Press 'q' for quit.
        if char == 'e':
            quit()

        # Press 'w' for up.
        if char == 'z' and checkboard(self, Bomberman.bombera,
                                      Bomberman.bomberb - 1) == 'empty':
            if checkboard(self, Bomberman.bombera,
                          Bomberman.bomberb) != 'bomb':
                for j in range(0, 4):
                    Board.board[(Bomberman.bomberb + 1) *
                                2][(Bomberman.bombera + 1) * 4 + j] = ' '
                    Board.board[(Bomberman.bomberb + 1) * 2 +
                                1][(Bomberman.bombera + 1) * 4 + j] = ' '

            Bomberman.bomberb = Bomberman.bomberb - 1

            for j in range(0, 4):
                Board.board[(Bomberman.bomberb + 1) *
                            2][(Bomberman.bombera + 1) * 4 + j] = "\033[94m"+'B'+"\033[0m"
                Board.board[(Bomberman.bomberb + 1) * 2 +
                            1][(Bomberman.bombera + 1) * 4 + j] = "\033[94m"+'B'+"\033[0m"

        # Press 's' for down.
        if char == 's' and checkboard(self, Bomberman.bombera,
                                      Bomberman.bomberb + 1) == 'empty':
            if checkboard(self, Bomberman.bombera,
                          Bomberman.bomberb) != 'bomb':
                for j in range(0, 4):
                    Board.board[(Bomberman.bomberb + 1) *
                                2][(Bomberman.bombera + 1) * 4 + j] = ' '
                    Board.board[(Bomberman.bomberb + 1) * 2 +
                                1][(Bomberman.bombera + 1) * 4 + j] = ' '

            Bomberman.bomberb = Bomberman.bomberb + 1

            for j in range(0, 4):
                Board.board[(Bomberman.bomberb + 1) *
                            2][(Bomberman.bombera + 1) * 4 + j] = "\033[94m"+'B'+"\033[0m"
                Board.board[(Bomberman.bomberb + 1) * 2 +
                            1][(Bomberman.bombera + 1) * 4 + j] = "\033[94m"+'B'+"\033[0m"

        # Press 'a' for left.
        if char == 'q' and checkboard(self,
                                      Bomberman.bombera - 1,
                                      Bomberman.bomberb) == 'empty':
            if checkboard(self, Bomberman.bombera,
                          Bomberman.bomberb) != 'bomb':
                for j in range(0, 4):
                    Board.board[(Bomberman.bomberb + 1) *
                                2][(Bomberman.bombera + 1) * 4 + j] = ' '
                    Board.board[(Bomberman.bomberb + 1) * 2 +
                                1][(Bomberman.bombera + 1) * 4 + j] = ' '

            Bomberman.bombera = Bomberman.bombera - 1

            for j in range(0, 4):
                Board.board[(Bomberman.bomberb + 1) *
                            2][(Bomberman.bombera + 1) * 4 + j] = "\033[94m"+'B'+"\033[0m"
                Board.board[(Bomberman.bomberb + 1) * 2 +
                            1][(Bomberman.bombera + 1) * 4 + j] = "\033[94m"+'B'+"\033[0m"

        # Press 'd' for right.
        if char == 'd' and checkboard(self,
                                      Bomberman.bombera + 1,
                                      Bomberman.bomberb) == 'empty':
            if checkboard(self, Bomberman.bombera,
                          Bomberman.bomberb) != 'bomb':
                for j in range(0, 4):
                    Board.board[(Bomberman.bomberb + 1) *
                                2][(Bomberman.bombera + 1) * 4 + j] = ' '
                    Board.board[(Bomberman.bomberb + 1) * 2 +
                                1][(Bomberman.bombera + 1) * 4 + j] = ' '

            Bomberman.bombera = Bomberman.bombera + 1

            for j in range(0, 4):
                Board.board[(Bomberman.bomberb + 1) *
                            2][(Bomberman.bombera + 1) * 4 + j] = "\033[94m"+'B'+"\033[0m"
                Board.board[(Bomberman.bomberb + 1) * 2 +
                            1][(Bomberman.bombera + 1) * 4 + j] = "\033[94m"+'B'+"\033[0m"

        # Press 'b' to plant a bomb.
        if char == 'b':
            self.generatebomb(Bomberman.bombera, Bomberman.bomberb)
    
    def movebomberman_auto_up(self):
        # Press 'z' for up.
        if checkboard(self, Bomberman.bombera,
                                      Bomberman.bomberb - 1) == 'empty':
            if checkboard(self, Bomberman.bombera,
                          Bomberman.bomberb) != 'bomb':
                for j in range(0, 4):
                    Board.board[(Bomberman.bomberb + 1) *
                                2][(Bomberman.bombera + 1) * 4 + j] = ' '
                    Board.board[(Bomberman.bomberb + 1) * 2 +
                                1][(Bomberman.bombera + 1) * 4 + j] = ' '

            Bomberman.bomberb = Bomberman.bomberb - 1

            for j in range(0, 4):
                Board.board[(Bomberman.bomberb + 1) *
                            2][(Bomberman.bombera + 1) * 4 + j] = "\033[94m"+'B'+"\033[0m"
                Board.board[(Bomberman.bomberb + 1) * 2 +
                            1][(Bomberman.bombera + 1) * 4 + j] = "\033[94m"+'B'+"\033[0m"
        
        return "up"
                
    def movebomberman_auto_down(self):
        if checkboard(self, Bomberman.bombera,
                                      Bomberman.bomberb + 1) == 'empty':
            if checkboard(self, Bomberman.bombera,
                          Bomberman.bomberb) != 'bomb':
                for j in range(0, 4):
                    Board.board[(Bomberman.bomberb + 1) *
                                2][(Bomberman.bombera + 1) * 4 + j] = ' '
                    Board.board[(Bomberman.bomberb + 1) * 2 +
                                1][(Bomberman.bombera + 1) * 4 + j] = ' '

            Bomberman.bomberb = Bomberman.bomberb + 1

            for j in range(0, 4):
                Board.board[(Bomberman.bomberb + 1) *
                            2][(Bomberman.bombera + 1) * 4 + j] = "\033[94m"+'B'+"\033[0m"
                Board.board[(Bomberman.bomberb + 1) * 2 +
                            1][(Bomberman.bombera + 1) * 4 + j] = "\033[94m"+'B'+"\033[0m"
            
        return "down"
                
    def movebomberman_auto_left(self):
        if checkboard(self,
                                      Bomberman.bombera - 1,
                                      Bomberman.bomberb) == 'empty':
            if checkboard(self, Bomberman.bombera,
                          Bomberman.bomberb) != 'bomb':
                for j in range(0, 4):
                    Board.board[(Bomberman.bomberb + 1) *
                                2][(Bomberman.bombera + 1) * 4 + j] = ' '
                    Board.board[(Bomberman.bomberb + 1) * 2 +
                                1][(Bomberman.bombera + 1) * 4 + j] = ' '

            Bomberman.bombera = Bomberman.bombera - 1

            for j in range(0, 4):
                Board.board[(Bomberman.bomberb + 1) *
                            2][(Bomberman.bombera + 1) * 4 + j] = "\033[94m"+'B'+"\033[0m"
                Board.board[(Bomberman.bomberb + 1) * 2 +
                            1][(Bomberman.bombera + 1) * 4 + j] = "\033[94m"+'B'+"\033[0m"
            
        return "left"

    def movebomberman_auto_right(self):
        
        if  checkboard(self,
                                      Bomberman.bombera + 1,
                                      Bomberman.bomberb) == 'empty':
            if checkboard(self, Bomberman.bombera,
                          Bomberman.bomberb) != 'bomb':
                for j in range(0, 4):
                    Board.board[(Bomberman.bomberb + 1) *
                                2][(Bomberman.bombera + 1) * 4 + j] = ' '
                    Board.board[(Bomberman.bomberb + 1) * 2 +
                                1][(Bomberman.bombera + 1) * 4 + j] = ' '

            Bomberman.bombera = Bomberman.bombera + 1

            for j in range(0, 4):
                Board.board[(Bomberman.bomberb + 1) *
                            2][(Bomberman.bombera + 1) * 4 + j] = "\033[94m"+'B'+"\033[0m"
                Board.board[(Bomberman.bomberb + 1) * 2 +
                            1][(Bomberman.bombera + 1) * 4 + j] = "\033[94m"+'B'+"\033[0m"
    
        return "right"
    def movebomberman_auto_plant(self):
        # Check if there's already a bomb nearby to prevent multiple bombs
        directions = [(0,1), (1,0), (0,-1), (-1,0)]
        for dx, dy in directions:
            adj_x = Bomberman.bombera + dx
            adj_y = Bomberman.bomberb + dy
            if checkboard(self, adj_x, adj_y) == 'bomb':
                return ""
        self.generatebomb(Bomberman.bombera, Bomberman.bomberb)
        return ' planted'
        

    def move_bomberman_towards_target(self):
        bomberman_pos = (Bomberman.bombera, Bomberman.bomberb)
        targets = algo_A_star.find_all_targets()
        
        if not targets:
            print("Bomberman has killed all enemies! Congratulations!")
            quit()
            return  # No targets available
        
        closest_target = algo_A_star.find_closest_target(targets, bomberman_pos)
        path = algo_A_star.a_star_search(bomberman_pos, closest_target)
        
        if path and len(path) > 3:
            next_move = path[1]  # The immediate next position in the path
            # Code to move bomberman to next_move goes here
            if (next_move[0] > bomberman_pos[0]):
                return self.movebomberman_auto_right()  # Move right (increase column)
            elif (next_move[0] < bomberman_pos[0]):
                return self.movebomberman_auto_left()   # Move left (decrease column)
            elif (next_move[1] > bomberman_pos[1]):
                return self.movebomberman_auto_down()   # Move down (increase row)
            elif (next_move[1] < bomberman_pos[1]):
                return self.movebomberman_auto_up()     # Move up (decrease row)
        elif path and len(path) <= 3:
            # Target is adjacent or path is blocked - plant bomb and flee to avoid explosion
            result = self.movebomberman_auto_plant()

            # Choose flee direction based on enemy position and bomb risk.
            enemy = closest_target
            dx = enemy[0] - bomberman_pos[0]
            dy = enemy[1] - bomberman_pos[1]

            preferred = []
            if abs(dx) >= abs(dy):
                if dx > 0:
                    preferred.append(('left', bomberman_pos[0] - 1, bomberman_pos[1], self.movebomberman_auto_left))
                elif dx < 0:
                    preferred.append(('right', bomberman_pos[0] + 1, bomberman_pos[1], self.movebomberman_auto_right))
                if dy > 0:
                    preferred.append(('up', bomberman_pos[0], bomberman_pos[1] - 1, self.movebomberman_auto_up))
                elif dy < 0:
                    preferred.append(('down', bomberman_pos[0], bomberman_pos[1] + 1, self.movebomberman_auto_down))
            else:
                if dy > 0:
                    preferred.append(('up', bomberman_pos[0], bomberman_pos[1] - 1, self.movebomberman_auto_up))
                elif dy < 0:
                    preferred.append(('down', bomberman_pos[0], bomberman_pos[1] + 1, self.movebomberman_auto_down))
                if dx > 0:
                    preferred.append(('left', bomberman_pos[0] - 1, bomberman_pos[1], self.movebomberman_auto_left))
                elif dx < 0:
                    preferred.append(('right', bomberman_pos[0] + 1, bomberman_pos[1], self.movebomberman_auto_right))

            # Add all other directions as fallback.
            all_moves = [
                ('left', bomberman_pos[0] - 1, bomberman_pos[1], self.movebomberman_auto_left),
                ('right', bomberman_pos[0] + 1, bomberman_pos[1], self.movebomberman_auto_right),
                ('up', bomberman_pos[0], bomberman_pos[1] - 1, self.movebomberman_auto_up),
                ('down', bomberman_pos[0], bomberman_pos[1] + 1, self.movebomberman_auto_down),
            ]
            for move in all_moves:
                if move not in preferred:
                    preferred.append(move)

            moved = False
            for _, nx, ny, fn in preferred:
                if checkboard(self, nx, ny) == 'empty':
                    return fn() + result  # Move and indicate bomb planted
                    moved = True
                    break

            # If the preferred direction is blocked, choose the empty move that maximizes distance from enemy.
            if not moved:
                best_move = None
                best_score = -1
                for _, nx, ny, fn in all_moves:
                    if checkboard(self, nx, ny) != 'empty':
                        continue
                    score = abs(nx - enemy[0]) + abs(ny - enemy[1])
                    if score > best_score:
                        best_score = score
                        best_move = fn
                if best_move:
                    return best_move()  + result  # Move and indicate bomb planted
                else:
                    return result  # No safe move, plant bomb and stay in place
        else:
            # No direct path to target, try to find a position to bomb bricks blocking the way
            bomb_pos = algo_A_star.find_bomb_position_for_trapped_target(bomberman_pos, closest_target)
            if bomb_pos:
                bomb_path = algo_A_star.a_star_search(bomberman_pos, bomb_pos)
                if bomb_path and len(bomb_path) > 1:
                    next_move = bomb_path[1]
                    if (next_move[0] > bomberman_pos[0]):
                        return self.movebomberman_auto_right()
                    elif (next_move[0] < bomberman_pos[0]):
                        return self.movebomberman_auto_left()
                    elif (next_move[1] > bomberman_pos[1]):
                        return self.movebomberman_auto_down()
                    elif (next_move[1] < bomberman_pos[1]):
                        return self.movebomberman_auto_up()
                elif bomb_path and len(bomb_path) == 1:
                    # At the bomb position, plant bomb
                    result = self.movebomberman_auto_plant()
                    # Choose flee direction based on enemy position and bomb risk.
                    enemy = closest_target
                    dx = enemy[0] - bomberman_pos[0]
                    dy = enemy[1] - bomberman_pos[1]

                    preferred = []
                    if abs(dx) >= abs(dy):
                        if dx > 0:
                            preferred.append(('left', bomberman_pos[0] - 1, bomberman_pos[1], self.movebomberman_auto_left))
                        elif dx < 0:
                            preferred.append(('right', bomberman_pos[0] + 1, bomberman_pos[1], self.movebomberman_auto_right))
                        if dy > 0:
                            preferred.append(('up', bomberman_pos[0], bomberman_pos[1] - 1, self.movebomberman_auto_up))
                        elif dy < 0:
                            preferred.append(('down', bomberman_pos[0], bomberman_pos[1] + 1, self.movebomberman_auto_down))
                    else:
                        if dy > 0:
                            preferred.append(('up', bomberman_pos[0], bomberman_pos[1] - 1, self.movebomberman_auto_up))
                        elif dy < 0:
                            preferred.append(('down', bomberman_pos[0], bomberman_pos[1] + 1, self.movebomberman_auto_down))
                        if dx > 0:
                            preferred.append(('left', bomberman_pos[0] - 1, bomberman_pos[1], self.movebomberman_auto_left))
                        elif dx < 0:
                            preferred.append(('right', bomberman_pos[0] + 1, bomberman_pos[1], self.movebomberman_auto_right))

                    # Add all other directions as fallback.
                    all_moves = [
                        ('left', bomberman_pos[0] - 1, bomberman_pos[1], self.movebomberman_auto_left),
                        ('right', bomberman_pos[0] + 1, bomberman_pos[1], self.movebomberman_auto_right),
                        ('up', bomberman_pos[0], bomberman_pos[1] - 1, self.movebomberman_auto_up),
                        ('down', bomberman_pos[0], bomberman_pos[1] + 1, self.movebomberman_auto_down),
                    ]
                    for move in all_moves:
                        if move not in preferred:
                            preferred.append(move)

                    moved = False
                    for _, nx, ny, fn in preferred:
                        if checkboard(self, nx, ny) == 'empty':
                            return fn() + result  # Move and indicate bomb planted
                            moved = True
                            break

                    # If the preferred direction is blocked, choose the empty move that maximizes distance from enemy.
                    if not moved:
                        best_move = None
                        best_score = -1
                        for _, nx, ny, fn in all_moves:
                            if checkboard(self, nx, ny) != 'empty':
                                continue
                            score = abs(nx - enemy[0]) + abs(ny - enemy[1])
                            if score > best_score:
                                best_score = score
                                best_move = fn
                        if best_move:
                            return best_move()  + result  # Move and indicate bomb planted
                        else:
                            return result  # No safe move, plant bomb and stay in place

            return "stay"  # No path found, stay in place   

    def move_bomberman_with_neuron_network(self,model):
        state = extract_features()
        state_tensor = torch.tensor(state, dtype=torch.float32)
        logits = model(state_tensor)
        action = torch.argmax(logits).item()
        if action == 0:
            return None  # Stay in place
        elif action == 1:
            return self.movebomberman_auto_plant()
        elif action == 2:
            return self.movebomberman_auto_down()
        elif action == 3:
            self.movebomberman_auto_plant()
            return self.movebomberman_auto_down()
        elif action == 4:
            return self.movebomberman_auto_left()
        elif action == 5:
            self.movebomberman_auto_plant()
            return self.movebomberman_auto_left()
        elif action == 6:
            return self.movebomberman_auto_right()
        elif action == 7:
            self.movebomberman_auto_plant()
            return self.movebomberman_auto_right()
        elif action == 8:
            return None  # Stay in place (alternative to action 0)
        elif action == 9:
            return self.movebomberman_auto_up()
        elif action == 10:
            self.movebomberman_auto_plant()
            return self.movebomberman_auto_up()
        else:
            return None