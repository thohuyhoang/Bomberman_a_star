import torch
import torch.nn as nn
import torch.optim as optim
import import_data

class BombermanAgent(nn.Module):
    def __init__(self, input_size=50, output_size=6):
        super().__init__()
        self.network = nn.Sequential(
            nn.Linear(input_size, 128),
            nn.ReLU(),
            nn.Dropout(0.2),          # Prevent overfitting
            
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Dropout(0.2),
            
            nn.Linear(64, 32),
            nn.ReLU(),
            
            nn.Linear(32, output_size)  # Output: logits for 6 actions
        )
    
    def forward(self, x):
        return self.network(x)


if __name__ == "__main__":

    model = BombermanAgent(input_size=34, output_size=11)

    criterion = nn.CrossEntropyLoss()      # Loss for classification
    optimizer = optim.Adam(model.parameters(), lr=0.001)
    batch_size = 32
    epochs = 100

    # Load training data
    states, actions, mapping = import_data.import_training_data()
    torch.save(mapping, 'action_mapping.pth')  # Save the mapping for later use
    states = torch.tensor(states, dtype=torch.float32)
    actions = torch.tensor(actions, dtype=torch.long)

    # Create batches
    dataset = torch.utils.data.TensorDataset(states, actions)
    dataloader = torch.utils.data.DataLoader(dataset, batch_size=batch_size, shuffle=True)

    # Training
    for epoch in range(epochs):
        total_loss = 0
        correct = 0
        
        for batch_states, batch_actions in dataloader:
            # Forward pass: predict actions
            logits = model(batch_states)  # Shape: (batch_size, 6)
            
            # Calculate loss: how wrong were we?
            loss = criterion(logits, batch_actions)
            
            # Backward pass: update weights
            optimizer.zero_grad()         # Clear old gradients
            loss.backward()               # Calculate new gradients
            optimizer.step()              # Update weights
            
            # Track accuracy
            predictions = torch.argmax(logits, dim=1)
            correct += (predictions == batch_actions).sum().item()
            total_loss += loss.item()
        
        accuracy = correct / len(states) * 100
        print(f"Epoch {epoch+1}/{epochs} | Loss: {total_loss:.4f} | Accuracy: {accuracy:.2f}%")

    print("✅ Phase 1 Complete: Network now plays like A*")
    torch.save(model.state_dict(), 'phase1_model.pth')