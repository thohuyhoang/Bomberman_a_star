''' The run file
# Instances of classes created here
# for running the application.'''

import os
import time
from algo_A_star import a_star_search, find_all_targets, find_closest_target
from bomberman import Bomberman
from check import checkboard
from features import extract_features
from manage import Manage
from training import BombermanAgent
import csv

def run_game():

    # TEST is an object of Bomberman
    TEST = Bomberman()

    # TEST1 is an object of Manage
    TEST1 = Manage()

    # the initial Welcome Print.
    print("")
    print("Welcome, to this rendition of Bomberman!")
    print("")
    print("Starting the game automatically...")
    # TAKENINPUT = input()  # Removed to start without user input

    # This generates bricks on the board
    TEST.generatebricks()
    # This generates enemies on the board
    TEST.generateenemies()
    # This generates the bomberman
    TEST.generatebomberman()

    i = 0
    while True:
        os.system("tput reset")
        TEST1.printhead()
        TEST.getprint()
        # bomberman_pos = (Bomberman.bombera, Bomberman.bomberb)
        # targets = find_all_targets()
        # print("Bomberman position:", bomberman_pos)
        # print("Targets found:", targets)
        # closest_target = find_closest_target(targets, bomberman_pos)
        # print("Closest target:", closest_target)

        # if closest_target:
        #     path = a_star_search(bomberman_pos, closest_target)
        #     print("Path to closest target:", path)
        # else:
        #     print("No targets found.")
        

        if i == 4:
            TEST.moveenemies()
            TEST.bombcounter()
            TEST1.timer()
            #states = extract_features()
            extract_features =TEST.move_bomberman_towards_target()
            #append_csv_row("training_data.csv", states, expert_action)
            #TEST.movebomberman_auto_right()
            i = 1
        TEST.movebomberman()
        
        if i == 2:
            #states = extract_features()
            TEST.move_bomberman_towards_target()
            #append_csv_row("training_data.csv", states, expert_action)
        i = i + 1
        time.sleep(0.01)
   
def append_csv_row(filename, field1, field2, header=("states", "expert_action")):
    file_exists = os.path.exists(filename)
    write_header = not file_exists or os.path.getsize(filename) == 0

    with open(filename, "a", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        if write_header:
            writer.writerow(header)
        writer.writerow([field1, field2])
def run_game_with_neuron_network():
    model = BombermanAgent(input_size=34, output_size=11)   # recreate architecture first
    # TEST is an object of Bomberman
    TEST = Bomberman()

    # TEST1 is an object of Manage
    TEST1 = Manage()

    # the initial Welcome Print.
    print("")
    print("Welcome, to this rendition of Bomberman with Neuron Network!")
    print("")
    print("Starting the game automatically...")
    # TAKENINPUT = input()  # Removed to start without user input

    # This generates bricks on the board
    TEST.generatebricks()
    # This generates enemies on the board
    TEST.generateenemies()
    # This generates the bomberman
    TEST.generatebomberman()

    i = 0
    while True:
        os.system("tput reset")
        TEST1.printhead()
        TEST.getprint()
        # bomberman_pos = (Bomberman.bombera, Bomberman.bomberb)
        # targets = find_all_targets()
        # print("Bomberman position:", bomberman_pos)
        # print("Targets found:", targets)
        # closest_target = find_closest_target(targets, bomberman_pos)
        # print("Closest target:", closest_target)

        # if closest_target:
        #     path = a_star_search(bomberman_pos, closest_target)
        #     print("Path to closest target:", path)
        # else:
        #     print("No targets found.")
        

        if i == 4:
            TEST.moveenemies()
            TEST.bombcounter()
            TEST1.timer()
            TEST.move_bomberman_with_neuron_network(model = model)
            #TEST.movebomberman_auto_right()
            i = 1
        TEST.movebomberman()
        
        if i == 2:
            TEST.move_bomberman_with_neuron_network(model = model)
        i = i + 1
        time.sleep(0.01)
if __name__ == "__main__":
    run_game_with_neuron_network()

    #run_game()  
    


