import csv
import numpy as np

def import_training_data(filename='training_data.csv'):
    states = []
    actions = []

    with open(filename, 'r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            # Parse states: remove brackets and split into floats
            state_str = row['states'].strip('[]')
            state_array = np.array([float(x) for x in state_str.split()])
            states.append(state_array)

            # Collect actions as strings
            actions.append(row['expert_action'])

    # Convert states to numpy array
    states = np.array(states)

    # Create mapping from unique actions to integers
    action_set = sorted(set(actions))
    action_mapping = {action: i for i, action in enumerate(action_set)}
    actions_encoded = np.array([action_mapping[action] for action in actions])

    return states, actions_encoded, action_mapping

if __name__ == "__main__":
    states, actions, mapping = import_training_data()
    print("States shape:", states.shape)
    print("Actions shape:", actions.shape)
    print("Action mapping:", mapping)
    print("Sample state:", states[0])
    print("Sample action:", actions[0])