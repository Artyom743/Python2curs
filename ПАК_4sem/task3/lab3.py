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
from sklearn.manifold import TSNE
import numpy as np
from torch.utils.data import Dataset, DataLoader

data_learn = []
data_test = []

count_learn = 0
count_test = 0
count = 0

folders = natsort.natsorted([
    d for d in os.listdir("EuroSAT_RGB") 
    if os.path.isdir(os.path.join("EuroSAT_RGB", d))
])

folder_to_class = {}

for folder in folders:
    
    folder_to_class[folder] = count

    folder_path = os.path.join("EuroSAT_RGB", folder)
    
    files = natsort.natsorted([
        f for f in os.listdir(folder_path)
        if os.path.isfile(os.path.join(folder_path, f))
    ])
    
    for file in files[:2400]:
        data_learn.append(os.path.join(folder_path, file))
        count_learn += 1
    count+=1

for folder in folders:
    folder_path = os.path.join("EuroSAT_RGB", folder)
    
    files = natsort.natsorted([
        f for f in os.listdir(folder_path)
        if os.path.isfile(os.path.join(folder_path, f))
    ])
    
    for file in files[2400:]:
        data_test.append(os.path.join(folder_path, file))
        count_test += 1

preproces = torchvision.transforms.Compose([
    torchvision.transforms.ToPILImage(),
    torchvision.transforms.Resize((224, 224)),
    torchvision.transforms.ToTensor(),
    torchvision.transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
])

# Создание Датасета (мой способ перегружал память (фотографий слишком много, на 14 гб) и нейросеть посоветовала мне использовать Dataset)


class EuroSATDataset(Dataset):
    def __init__(self, file_paths, transform, folder_to_class):
        self.file_paths = file_paths
        self.transform = transform
        self.folder_to_class = folder_to_class

    def __len__(self):
        return len(self.file_paths)
    
    def __getitem__(self, idx):
        img_path = self.file_paths[idx]
        
        img = cv2.imread(img_path)
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img = self.transform(img)
        
        class_name = os.path.basename(os.path.dirname(img_path))
        label = self.folder_to_class[class_name]
        
        return img, label

train_dataset = EuroSATDataset(data_learn, preproces, folder_to_class)
test_dataset = EuroSATDataset(data_test, preproces, folder_to_class)

batch_size = 32 
train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True, num_workers=0)
test_loader = DataLoader(test_dataset, batch_size=batch_size, shuffle=False, num_workers=0)

class CosineComponent(nn.Module):
    
    def __init__(self, emb_size, output_classes):
        super().__init__()
        self.W = nn.Parameter(torch.Tensor(emb_size, output_classes))
        nn.init.kaiming_uniform_(self.W)

    def forward(self, x):
        x_norm = F.normalize(x)
        W_norm = F.normalize(self.W, dim=0)
        return x_norm @ W_norm

def arcface_loss(cosine, target, output_classes, m=.4):
    cosine = cosine.clip(-1+1e-7, 1-1e-7) 
    arcosine = cosine.arccos()
    arcosine += F.one_hot(target, num_classes = output_classes) * m
    cosine2 = arcosine.cos()
    return F.cross_entropy(cosine2, target)

class Encoder(nn.Module):
    def __init__(self):
        super().__init__()
        self.enc = nn.Sequential(
            nn.Conv2d(3, 32, kernel_size=3, padding=1),
            nn.BatchNorm2d(32),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(64, 128, kernel_size=3, padding=1),
            nn.BatchNorm2d(128),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(128, 256, kernel_size=3, padding=1),
            nn.BatchNorm2d(256),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.AdaptiveAvgPool2d((1, 1)),
        )
        self.enc_cont = nn.Sequential(
            nn.Linear(256, 512),
            nn.BatchNorm1d(512),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(512, 128)
        )
    def forward(self,img):
        img = self.enc(img)
        img = img.view(img.size(0), -1)
        return self.enc_cont(img)
    
emb_size = 128
count_classes = len(folder_to_class)

encoder = Encoder()
cosine = CosineComponent(emb_size, count_classes)

optimizer = torch.optim.Adam(
    list(encoder.parameters()) + list(cosine.parameters()), lr=0.01
)



#Обучение 


for epoch in range(3):
    total_loss = 0
    
    for batch_idx, (images, labels) in enumerate(train_loader):
        optimizer.zero_grad()
        embeddings = encoder(images)
        cosine_scores = cosine(embeddings)
        loss = arcface_loss(cosine_scores, labels, count_classes)
        loss.backward()
        optimizer.step()
        
        total_loss += loss.item()
        
        if batch_idx % 10 == 0:
            print(f"Эпоха {epoch+1}, Батч {batch_idx}/{len(train_loader)}, Loss: {loss.item():.4f}")
    
    print(f"Эпоха {epoch+1} завершена, Средний loss: {total_loss/len(train_loader):.4f}")



#Визуализация


encoder.eval()
all_embeddings = []
all_labels = []


with torch.no_grad():
    for images, labels in test_loader:
        embeddings = encoder(images)
        all_embeddings.append(embeddings.cpu().numpy())
        all_labels.extend(labels.cpu().numpy())

# t-SNE


embeddings = np.vstack(all_embeddings)

if len(embeddings) > 1000:
    indices = random.sample(range(len(embeddings)), 1000)
    embeddings = embeddings[indices]
    all_labels = [all_labels[i] for i in indices]

tsne = TSNE(n_components=2, random_state=42)
emb_2d = tsne.fit_transform(embeddings)

plt.figure(figsize=(10, 8))
plt.scatter(emb_2d[:, 0], emb_2d[:, 1], c=all_labels, cmap='tab20', alpha=0.6, s=5)
plt.colorbar()
plt.title('t-SNE визуализация эмбеддингов')
plt.show()

fig, axes = plt.subplots(5, 3, figsize=(12, 15))
for i in range(5):
    idx1, idx2 = random.sample(range(len(data_test)), 2)
    
    img1 = cv2.imread(data_test[idx1])
    img1 = cv2.cvtColor(img1, cv2.COLOR_BGR2RGB)
    img2 = cv2.imread(data_test[idx2])
    img2 = cv2.cvtColor(img2, cv2.COLOR_BGR2RGB)
    
    with torch.no_grad():
        emb1 = encoder(preproces(img1).unsqueeze(0)).cpu().numpy().flatten()
        emb2 = encoder(preproces(img2).unsqueeze(0)).cpu().numpy().flatten()
    
    emb1_norm = emb1 / np.linalg.norm(emb1)
    emb2_norm = emb2 / np.linalg.norm(emb2)
    dist = 1 - np.dot(emb1_norm, emb2_norm)
    
    axes[i, 0].imshow(img1)
    axes[i, 0].axis('off')
    axes[i, 1].imshow(img2)
    axes[i, 1].axis('off')
    
    class1 = os.path.basename(os.path.dirname(data_test[idx1]))
    class2 = os.path.basename(os.path.dirname(data_test[idx2]))
    color = 'green' if class1 == class2 else 'red'
    axes[i, 2].text(0.5, 0.5, f'd={dist:.3f}\n{class1==class2}', 
                   ha='center', va='center', color=color)
    axes[i, 2].axis('off')

plt.tight_layout()
plt.show()