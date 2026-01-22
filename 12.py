import torch
import torch.nn as nn

# 1


# class SimpleModel(nn.Module):
#     def __init__(self, in_ch, out_ch):
#         super().__init__()
#         self.model = nn.Sequential(
#             nn.Linear(in_ch, 32),
#             nn.ReLU(),
#             nn.Linear(32, out_ch, bias=False),
#             nn.ReLU()
#         )
        
#     def forward(self, x):
#         return self.model(x)
    
# model = SimpleModel(64, 10)
# model.eval()

# test_input = torch.randn(1, 64)

# with torch.no_grad():
#     prediction = model(test_input)
    
# print("Предсказание:", prediction)
# print("Размер предсказания:", prediction.shape)


# 2

# class SimpleModel2(nn.Module):
#     def __init__(self):
#         super().__init__()
#         self.sl1 = nn.Linear(256, 64)
#         self.sl2 = nn.Linear(64, 16)
#         self.sl3 = nn.Linear(16, 4)
#         self.rlu = nn.ReLU()
#         self.tch = nn.Tanh()
#         self.sftmx = nn.Softmax()
#     def forward(self, x):
#         h = self.sl1(x)
#         h = self.rlu(h)
#         h = self.sl2(h)
#         h = self.tch(h)
#         h = self.sl3(h)
#         y = self.sftmx(h)
#         return y

# 3
# class SimpleModel3(nn.Module):
#     def __init__(self):
#         super().__init__()
#         self.conv1 = nn.Conv2d(3,8, kernel_size=2, padding=0)
#         self.conv2 = nn.Conv2d(8,16, kernel_size=2, padding=0)
#         self.mxpl1 = nn.MaxPool2d(2,2)
#         self.mxpl2 = nn.MaxPool2d(2,2)
#         self.relu = nn.ReLU()
#     def forward(self, x):
#         h = self.conv1(x)
#         h = self.relu(h)
#         h = self.mxpl1(h)
#         h = self.conv2(h)
#         h = self.relu(h)
#         y = self.mxpl2(h)
#         return y 
    
# model = SimpleModel3()


# x = torch.randn(4, 3, 19, 19)
# print(f"Вход: {x.shape}")

# with torch.no_grad():
#     output = model(x)
#     print(f"Выход: {output.shape}")

# 4
# class CombinedModel(nn.Module):
#     def __init__(self):
#         super().__init__()
#         self.conv1 = nn.Conv2d(3, 8, kernel_size=2, padding=0)
#         self.conv2 = nn.Conv2d(8, 16, kernel_size=2, padding=0)
#         self.mxpl1 = nn.MaxPool2d(2, 2)
#         self.mxpl2 = nn.MaxPool2d(2, 2)
#         self.relu = nn.ReLU()
#         self.flatten = nn.Flatten()
#         self.sl1 = nn.Linear(256, 64)
#         self.sl2 = nn.Linear(64, 16)
#         self.sl3 = nn.Linear(16, 4)
#         self.tch = nn.Tanh()
#         self.sftmx = nn.Softmax(dim=1)
    
#     def forward(self, x):
#         h = self.conv1(x)
#         h = self.relu(h)
#         h = self.mxpl1(h)
#         h = self.conv2(h)
#         h = self.relu(h)
#         h = self.mxpl2(h)
#         h = self.flatten(h) 
#         h = self.sl1(h)
#         h = self.relu(h)
#         h = self.sl2(h)
#         h = self.tch(h)
#         h = self.sl3(h)
#         y = self.sftmx(h)
#         return y

# model = CombinedModel()
# x = torch.randn(4, 3, 19, 19)
# print(f"Вход: {x.shape}")

# with torch.no_grad():
#     output = model(x)
#     print(f"Выход: {output.shape}")
#     print(f"Сумма по классам: {output.sum(dim=1)}")



