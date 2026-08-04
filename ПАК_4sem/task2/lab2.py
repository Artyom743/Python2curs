import matplotlib.image as mpimg
import os
import cv2
import matplotlib.pyplot as plt
import torchvision
import natsort
import random
import torch
import torch.nn as nn
import torch.nn.functional as F


# def BCELoss(output, target):
#     return (- (target * math.log(output) + (1 - target) * math.log(1 - output)))

def BCEloss(output, target):
    epsilon = 1e-7
    loss = -(target * torch.log(output + epsilon) + (1 - target) * torch.log(1 - output + epsilon))
    return loss.mean()

count = 0
oneortwo = 1
t_learn1 = []
t_learn2 = []
t_test1 = []
t_test2 = []

folders = natsort.natsorted([
    d for d in os.listdir("Dataset") 
    if os.path.isdir(os.path.join("Dataset", d))
])

for folder in folders[:35]:
    folder_path = os.path.join("Dataset", folder)
    
    files = natsort.natsorted([
        f for f in os.listdir(folder_path)
        if os.path.isfile(os.path.join(folder_path, f))
    ])
    
    for file in files:
        if oneortwo == 1:
            t_learn1.append(os.path.join(folder_path, file))
            oneortwo = 2
        else:
            t_learn2.append(os.path.join(folder_path, file))
            oneortwo = 1
    
    count += 1

for folder in folders[35:]:
    folder_path = os.path.join("Dataset", folder)
    
    files = natsort.natsorted([
        f for f in os.listdir(folder_path)
        if os.path.isfile(os.path.join(folder_path, f))
    ])
    
    for file in files:
        if oneortwo == 1:
            t_test1.append(os.path.join(folder_path, file))
            oneortwo = 2
        else:
            t_test2.append(os.path.join(folder_path, file))
            oneortwo = 1
random.shuffle(t_learn1)
random.shuffle(t_learn2)
target_learn = []
random.shuffle(t_test1)
random.shuffle(t_test2)
target_test = []

for i in zip(t_learn1, t_learn2):
    if(i[0][9:11] == i[1][9:11]):
        target_learn.append(1)
    else:
        target_learn.append(0)

for i in zip(t_test1, t_test2):
    if(i[0][9:11] == i[1][9:11]):
        target_test.append(1)
    else:
        target_test.append(0)

target_learn_tensor = torch.tensor(target_learn, dtype=torch.float32)

preprocess = torchvision.transforms.Compose([
    torchvision.transforms.ToPILImage(),
    torchvision.transforms.ToTensor(),
    torchvision.transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])

class SiameseResNet(nn.Module):
    def __init__(self):
        super().__init__()
        
        self.resnet = torchvision.models.resnet18(weights='DEFAULT')
        
        for param in self.resnet.parameters():
            param.requires_grad = True
        
        self.feature_extractor = nn.Sequential(*list(self.resnet.children())[:-1])

        self.projection = nn.Linear(512, 128)
        
    def forward(self, x1, x2):

        features1 = self.feature_extractor(x1)
        features2 = self.feature_extractor(x2)
        
        features1 = features1.view(features1.size(0), -1)
        features2 = features2.view(features2.size(0), -1)

        features1 = self.projection(features1)
        features2 = self.projection(features2)
        
        features1 = F.normalize(features1, p=2, dim=1)
        features2 = F.normalize(features2, p=2, dim=1)
        
        return features1, features2

# Использование
model = SiameseResNet()
optimizer = torch.optim.Adam([
    {'params': model.resnet.parameters(), 'lr': 0.00001},  # медленно для ResNet
    {'params': model.projection.parameters(), 'lr': 0.001}  # быстро для проекции
])
model.train()
idx = 0

for epoch in range(25):
    lossl = 0
    count = 0
    for idx, (path1, path2, target) in enumerate(zip(t_learn1, t_learn2, target_learn)):
        count+=1
        optimizer.zero_grad()
        
        img1 = cv2.imread(path1, cv2.IMREAD_GRAYSCALE)
        img1 = cv2.cvtColor(img1, cv2.COLOR_GRAY2RGB) 
        img1 = preprocess(img1)
        
        img2 = cv2.imread(path2, cv2.IMREAD_GRAYSCALE)
        img2 = cv2.cvtColor(img2, cv2.COLOR_GRAY2RGB) 
        img2 = preprocess(img2)
        
        f1, f2 = model(img1[None,:,:,:], img2[None, :, :, :])
        cos_sim = F.cosine_similarity(f1, f2)
        
        probability = (cos_sim + 1) / 2
        target_tensor = torch.tensor([float(target)], dtype=torch.float32)
        loss = BCEloss(probability, target_tensor)
        
        lossl += loss.item()
        loss.backward()
        optimizer.step()
    print(f'{epoch}: {lossl/count:.4f}')

model.eval()

count_image = 0
tp = 0

with torch.no_grad():
    for idx, (path1, path2, target) in enumerate(zip(t_test1, t_test2, target_test)):
        count_image+=1
        img1_d = cv2.imread(path1, cv2.IMREAD_GRAYSCALE)
        img2_d = cv2.imread(path2, cv2.IMREAD_GRAYSCALE)

        img1 = cv2.imread(path1, cv2.IMREAD_GRAYSCALE)
        img1 = cv2.cvtColor(img1, cv2.COLOR_GRAY2RGB) 
        img1 = preprocess(img1)
        
        img2 = cv2.imread(path2, cv2.IMREAD_GRAYSCALE)
        img2 = cv2.cvtColor(img2, cv2.COLOR_GRAY2RGB) 
        img2 = preprocess(img2) 
        
        f1, f2 = model(img1[None,:,:,:], img2[None, :, :, :])
        cos_sim = F.cosine_similarity(f1, f2)
        
        probability = (cos_sim + 1) / 2  
        if((probability >=0.5 and target == 1) or (probability < 0.7 and target == 0)):
            tp+=1
            
        plt.figure(figsize=(10, 5))
        plt.suptitle(f'Probability: {probability.item():.2%}', fontsize=14)
        plt.subplot(1,2,1)
        plt.imshow(img1_d)
        plt.subplot(1,2,2)
        plt.imshow(img2_d)
        plt.show()
print(tp/count_image)

        
