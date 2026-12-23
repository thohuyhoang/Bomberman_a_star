import torch

data = torch.load("action_mapping.pth")

print(data)
print(type(data))