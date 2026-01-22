import torch
import torch.nn as nn
import torchvision

class MyModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.fl = nn.Flatten()
        self.rl = nn.ReLU()
        self.conv1 = nn.Conv2d(1, 16, kernel_size=5)
        self.conv2 = nn.Conv2d(16, 32, kernel_size=5)
        self.mxpl = nn.MaxPool2d(2, 2)
        self.ln = nn.Linear(512, 10)
    def forward(self, x):
        h = self.conv1(x)
        h = self.rl(h)
        h = self.mxpl(h)
        h = self.conv2(h)
        h = self.rl(h)
        h = self.mxpl(h)
        h = self.fl(h)
        y = self.ln(h)
        return y

train_dataset = torchvision.datasets.MNIST(
    root="./MNIST/train", train=True,
    transform=torchvision.transforms.ToTensor(),
    download=False)

test_dataset = torchvision.datasets.MNIST(
    root="./MNIST/test", train=False,
    transform=torchvision.transforms.ToTensor(),
    download=False)

train_loader = torch.utils.data.DataLoader(train_dataset, batch_size=64)
test_loader = torch.utils.data.DataLoader(test_dataset, batch_size=64)

model = MyModel()
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)


model.train()
for epoch in range(2):
    lossl = 0
    for batch, (data, target) in enumerate(train_loader):
        optimizer.zero_grad()
        output = model(data)
        loss = criterion(output, target)
        lossl = loss
        loss.backward()
        optimizer.step() 
    print(f'{epoch}: {lossl}')

model.eval()

with torch.no_grad():
    total = 0
    correct = 0
    for batch, (data, target) in enumerate(test_loader):
        output = model(data)
        _, predicted = torch.max(output, 1)
        
        correct += (predicted == target).sum().item()
        total += target.size(0)
accuracy = 100 * correct / total
print(accuracy)




        