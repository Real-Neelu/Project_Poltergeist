import torch
import random

class MockGNN(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.linear = torch.nn.Linear(10, 1)

    def forward(self, x):
        return torch.sigmoid(self.linear(x))

model = MockGNN()

def infer():
    x = torch.randn(1, 10)
    with torch.no_grad():
        score = model(x)
    return float(score.item())