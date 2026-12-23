import torch
from evaluate_agents import BombermanAgent

from import_data import import_training_data

model = BombermanAgent(input_size=34, output_size=11)   # recreate architecture first
model.load_state_dict(torch.load("phase1_model.pth"))
model.eval()  # Switch to evaluation mode
with torch.no_grad():
    state = import_training_data()[0][100]  # Get the first state from the imported data
    state_tensor = torch.tensor(state, dtype=torch.float32)
    print("Extracted features:", state_tensor)
    logits = model(state_tensor)
    action = torch.argmax(logits).item()  # Get best action
    print("Predicted action:", action)