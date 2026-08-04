import cv2
import matplotlib.pyplot as plt
import numpy as np
import torchvision
import torch
import math

image = cv2.imread('abc.png')
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

test_image = cv2.imread('Ab_C.jpg')
test_image = cv2.cvtColor(test_image, cv2.COLOR_BGR2RGB)

template = image[70:190, 410:595].copy()
plt.figure(figsize=(1, 1))
plt.imshow(template)
plt.show()

match = cv2.matchTemplate(image, template, cv2.TM_CCORR_NORMED)
plt.imshow(match)
plt.colorbar()
plt.show()

# define model
model = torchvision.models.resnet18(weights='DEFAULT')
layer4_features = None
avgpool_emb = None

# define hooks
def get_features(module, inputs, output):
    global layer4_features
    layer4_features = output

def get_embedding(module, inputs, output):
    global avgpool_emb
    avgpool_emb = output

model.layer4.register_forward_hook(get_features)
model.avgpool.register_forward_hook(get_embedding)
model.eval()

preprocess = torchvision.transforms.Compose([
    torchvision.transforms.ToPILImage(),
    torchvision.transforms.ToTensor(),
    torchvision.transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])

with torch.no_grad():
    dino = preprocess(template)
    model(dino[None,:,:,:])
    dino_features = avgpool_emb
    
    test_tensor = preprocess(test_image)
    model(test_tensor[None,:,:,:])
    test_image_features = layer4_features 


image_features = test_image_features.squeeze()
template_features = dino_features.squeeze()

h, w = image_features.shape[1:]

image_features = image_features.view((template_features.shape[0], -1))
heat_map = template_features @ image_features
heat_map = heat_map.view((h, w))

heat_map = (heat_map - heat_map.min()) / (heat_map.max() - heat_map.min() + 1e-8)
heat_map = (heat_map.squeeze().cpu().numpy() * 255).astype(np.uint8)
heat_map_rgb = cv2.resize(heat_map, (test_image.shape[1], test_image.shape[0]))
heat_map_rgb = cv2.applyColorMap(heat_map_rgb, cv2.COLORMAP_JET)
res = cv2.addWeighted(test_image, 0.5, heat_map_rgb, 0.5, 0)

plt.subplot(1, 2, 1)
plt.imshow(res)
plt.subplot(1, 2, 2)
plt.imshow(heat_map)
plt.show()