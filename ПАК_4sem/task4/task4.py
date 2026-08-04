import os
import torch 
import numpy as np
import torchvision
import torch.nn as nn
import torchvision.transforms as transforms
import torch.optim as optim
import matplotlib.pyplot as plt
import torch.nn.functional as F
from ipywidgets import interactive
 
from torchvision import datasets
from torch.utils.data import DataLoader
from torchvision.utils import save_image

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

NUM_EPOCHS = 50
LEARNING_RATE = 1e-3
BATCH_SIZE = 128
# image transformations
transform = transforms.Compose([
    transforms.ToTensor(),
])

trainset = datasets.FashionMNIST(
    root='./data',
    train=True, 
    download=False,
    transform=transform
)
testset = datasets.FashionMNIST(
    root='./data',
    train=False,
    download=False,
    transform=transform
)
# Dataloader
trainloader = DataLoader(
    trainset, 
    batch_size=BATCH_SIZE,
    shuffle=True
)
testloader = DataLoader(
    testset, 
    batch_size=BATCH_SIZE, 
    shuffle=True
)

class AnCoder_Var1(nn.Module):
    def __init__(self):
        super(AnCoder_Var1, self).__init__()
        self.encoder = nn.Sequential(
            nn.Linear(784, 512),
            nn.ReLU(),
            nn.Linear(512, 256),
            nn.ReLU(),
            nn.Linear(256, 128),
            nn.ReLU(),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Linear(64, 10),
            nn.ReLU()
        )
        self.decoder = nn.Sequential(
            nn.Linear(10, 64),
            nn.ReLU(),
            nn.Linear(64, 128),
            nn.ReLU(),
            nn.Linear(128, 256),
            nn.ReLU(),
            nn.Linear(256, 512),
            nn.ReLU(),
            nn.Linear(512, 784),
            nn.ReLU(),
        )
    def forward(self, img):
        img = self.encoder(img)
        img = self.decoder(img)
        return img
    def encode(self, img):
        img = self.encoder(img)
        return img
    def decode(self, img):
        img = self.decoder(img)
        return img
    
class AnCoder_Var2(nn.Module):
    def __init__(self):
        super(AnCoder_Var2, self).__init__()
        self.encoder = nn.Sequential(
            nn.Conv2d(1, 32, kernel_size=3, stride=2, padding=1),
            nn.BatchNorm2d(32),
            nn.ReLU(),
            
            nn.Conv2d(32, 64, kernel_size=3, stride=2, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            
            nn.Conv2d(64, 128, kernel_size=3, stride=2, padding=1),
            nn.BatchNorm2d(128),
            nn.ReLU(),
            
            nn.Conv2d(128, 256, kernel_size=3, stride=2, padding=1),
            nn.BatchNorm2d(256),
            nn.ReLU(),
            
            nn.Flatten(),
            nn.Linear(256 * 2 * 2, 32),
            nn.ReLU()
        )
        
        self.decoder = nn.Sequential(
            nn.Linear(32, 256 * 2 * 2),
            nn.ReLU(),
            nn.Unflatten(1, (256, 2, 2)),
            
            nn.Conv2d(256, 128, kernel_size=3, stride=2, padding=1),
            nn.BatchNorm2d(128),
            nn.ReLU(),
            
            nn.Conv2d(128, 64, kernel_size=3, stride=2, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            
            nn.Conv2d(64, 32, kernel_size=3, stride=2, padding=1),
            nn.BatchNorm2d(32),
            nn.ReLU(),
            
            nn.Conv2d(32, 16, kernel_size=3, stride=2, padding=1),
            nn.BatchNorm2d(16),
            nn.ReLU(),
            
            nn.Conv2d(16, 1, kernel_size=3, padding=1),
            nn.Sigmoid()
        )
    def forward(self, img):
        img = self.encoder(img)
        img = self.decoder(img)
        return img
    def encode(self, img):
        img = self.encoder(img)
        return img
    def decode(self, img):
        img = self.decoder(img)
        return img

    
net1 = AnCoder_Var1()
net2 = AnCoder_Var2()
criterion = nn.MSELoss() # nn.BCELoss() 
optimizer1 = optim.Adam(net1.parameters(), lr=LEARNING_RATE)
optimizer2 = optim.Adam(net2.parameters(), lr=LEARNING_RATE)

train_loss1 = []
train_loss2 = []

for epoch in range(NUM_EPOCHS):
    running_loss1 = 0.0
    running_loss2 = 0.0
    outputs1 = []
    outputs2 = []
    for batch, (images, labels) in enumerate(trainloader):
        images1 = images.view(images.size(0), -1)
        images2 = images.view(images.size(0), 1, 28, 28)
        optimizer1.zero_grad()
        optimizer2.zero_grad()
        output1 = net1(images1)
        outputs1 = output1
        output2 = net2(images2)
        outputs2 = output2
        loss1 = criterion(output1, images1)
        loss2 = criterion(output2, images2)
        loss1.backward()
        loss2.backward()
        optimizer1.step()
        optimizer2.step()
        running_loss1+=loss1.item()
        running_loss2+=loss2.item()
        if(batch%10 == 0):
            print(f'Эпоха: {epoch}, batch: {batch}, loss: {loss1.item():.4f}, {loss2.item():.4f}')
    loss1 = running_loss1 / len(trainloader)
    loss2 = running_loss2 / len(trainloader)
    train_loss1.append(loss1)
    train_loss2.append(loss2)

net1.eval()
net2.eval()

with torch.no_grad():
    for batch, (images, labels) in enumerate(testloader):
        images = images.view(images.size(0), -1)
        output1 = net1(images)
        output2 = net1(images)
        outputs1 = output1.view(output1.size(0), 1, 28, 28).cpu().data
        outputs2 = output2.view(output2.size(0), 1, 28, 28).cpu().data
        save_image(outputs1, 'fashionmnist_reconstruction_res1.png')
        save_image(outputs2, 'fashionmnist_reconstruction_res2.png')
        break

plt.figure()
plt.plot(train_loss1)
plt.title('Train Loss')
plt.xlabel('Epochs')
plt.ylabel('Loss')
plt.savefig('deep_ae_fashionmnist_loss1.png')

plt.figure()
plt.plot(train_loss2)
plt.title('Train Loss')
plt.xlabel('Epochs')
plt.ylabel('Loss')
plt.savefig('deep_ae_fashionmnist_loss2.png')

with torch.no_grad():
    fig, axes = plt.subplots(5, 5, figsize=(15, 15))
    fig.suptitle('Изменение z1 и z2 (z3=0.5, z4=0.5, остальные=0.5)', fontsize=16)
    
    for i, z1 in enumerate(np.linspace(0, 1, 5)):
        for j, z2 in enumerate(np.linspace(0, 1, 5)):
            z_full = torch.zeros(1, 10).to(device)
            z_full[0, 0] = z1
            z_full[0, 1] = z2
            z_full[0, 2] = 0.5
            z_full[0, 3] = 0.5
            z_full[0, 4:] = 0.5
            
            decoded = net1.decode(z_full)
            img = decoded.reshape(28, 28).cpu().detach().numpy()
            
            axes[i, j].imshow(img, cmap='gray')
            axes[i, j].axis('off')
            axes[i, j].set_title(f'z1={z1:.1f}, z2={z2:.1f}')
    
    plt.tight_layout()
    plt.show()