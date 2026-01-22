import numpy as np
import matplotlib.pyplot as plt
import torchvision
from IPython.display import Video
from sklearn.metrics import accuracy_score
from sklearn.manifold import TSNE
from sklearn.preprocessing import StandardScaler


plt.rcParams['figure.figsize'] = 10, 10 


def encode_label(j):
    # 5 -> [[0], [0], [0], [0], [0], [1], [0], [0], [0], [0]]
    e = np.zeros((10,1))
    e[j] = 1.0
    return e

def shape_data(data):
    features = [np.reshape(x[0][0].numpy(), (784,1)) for x in data]
    labels = [encode_label(y[1]) for y in data]
    return zip(features, labels)

def average_digit(data, digit):
    filtered_data = [x[0] for x in data if np.argmax(x[1]) == digit]
    filtered_array = np.asarray(filtered_data)
    return np.average(filtered_array, axis=0)

def binary_step(x):
    return 1.0 if x>=0 else 0

def predict(x, W, b):
    return binary_step((np.dot(W,x) + b)/ np.linalg.norm(W))

transform = torchvision.transforms.Compose([
                    torchvision.transforms.ToTensor(),
                    torchvision.transforms.Normalize((0.5), (0.5))
                                            ])

# Downloading the MNIST dataset
train_dataset = torchvision.datasets.MNIST(
    root="./MNIST/train", train=True,
    transform=torchvision.transforms.ToTensor(),
    download=False)

test_dataset = torchvision.datasets.MNIST(
    root="./MNIST/test", train=False,
    transform=torchvision.transforms.ToTensor(),
    download=False)


test1 = train_dataset[0]

test2 = [test1]
reshape = shape_data(test2)
list(reshape)

train = shape_data(train_dataset)
test = shape_data(test_dataset)

train = list(train)
test = list(test)

X_t_sne = []
X_t_sne_label = []

for i in range(10):
    count = 0
    vec_x = []
    for y in range(len(train)):
        x, label_vec = train[y]
        label = np.argmax(label_vec)
        if(label == i):
            vec_x.append(x)
            X_t_sne_label.append(i)
            count+=1
            if(count == 30):
                break
    X_t_sne.append(vec_x) 
    
X_tsne_flat = []
X_tsne_labels_flat = []


for digit in range(10):
    for vec in X_t_sne[digit]:
        X_tsne_flat.append(vec.flatten())
        X_tsne_labels_flat.append(digit)

X_tsne_flat = np.array(X_tsne_flat)
X_tsne_labels_flat = np.array(X_tsne_labels_flat)

scaler = StandardScaler()
X_normalized = scaler.fit_transform(X_tsne_flat)


print("Применение t-SNE...")
tsne = TSNE(n_components=2, 
            random_state=42, 
            perplexity=5, 
            learning_rate=50, 
            max_iter=1000)

X_tsne_result = tsne.fit_transform(X_normalized)

plt.figure(figsize=(12, 8))
colors = ['red', 'blue', 'green', 'orange', 'purple', 
          'brown', 'pink', 'gray', 'olive', 'cyan']

for digit in range(10):
    mask = X_tsne_labels_flat == digit
    plt.scatter(X_tsne_result[mask, 0], X_tsne_result[mask, 1], 
                c=colors[digit], label=str(digit), 
                alpha=0.7, s=50, edgecolors='black', linewidth=0.5)

plt.title('t-SNE визуализация MNIST изображений\n(по 30 изображений каждого класса)', fontsize=14)
plt.xlabel('t-SNE компонента 1', fontsize=12)
plt.ylabel('t-SNE компонента 2', fontsize=12)
plt.legend(title='Цифры', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()






avg_zero = average_digit(train, 0)
avg_one = average_digit(train, 1)
avg_two = average_digit(train, 2)
avg_three = average_digit(train, 3)
avg_four = average_digit(train, 4)
avg_five = average_digit(train, 5)
avg_six = average_digit(train, 6)
avg_seven = average_digit(train, 7)
avg_eight = average_digit(train, 8)
avg_nine = average_digit(train, 9)


x_1 = train[1][0] # 0
x_3 = train[3][0] # 1
x_4 = train[4][0] # 9
x_5 = train[4][0] # 2
x_0 = train[0][0] # 5
x_2 = train[2][0] # 4
x_7 = train[7][0] # 3
x_13 = train[13][0] # 6
x_15 = train[15][0] # 7
x_17 = train[17][0] # 8

W0 = np.transpose(avg_zero)
W1 = np.transpose(avg_one)
W2 = np.transpose(avg_two)
W3 = np.transpose(avg_three)
W4 = np.transpose(avg_four)
W5 = np.transpose(avg_five)
W6 = np.transpose(avg_six)
W7 = np.transpose(avg_seven)
W8 = np.transpose(avg_eight)
W9 = np.transpose(avg_nine)


bias = -45
bias2 = 0
def avg_pred0(x):
    return binary_step((np.dot(W0,x) + bias)/ np.linalg.norm(W0))

def avg_pred1(x):
    return binary_step((np.dot(W1,x) + bias)/ np.linalg.norm(W1))

def avg_pred2(x):
    return binary_step((np.dot(W2,x) + bias)/ np.linalg.norm(W2))

def avg_pred3(x):
    return binary_step((np.dot(W3,x) + bias)/ np.linalg.norm(W3))

def avg_pred4(x):
    return binary_step((np.dot(W4,x) + bias)/ np.linalg.norm(W4))

def avg_pred5(x):
    return binary_step((np.dot(W5,x) + bias)/ np.linalg.norm(W5))

def avg_pred6(x):
    return binary_step((np.dot(W6,x) + bias)/ np.linalg.norm(W6))

def avg_pred7(x):
    return binary_step((np.dot(W7,x) + bias)/ np.linalg.norm(W7))

def avg_pred8(x):
    return binary_step((np.dot(W8,x) + bias)/ np.linalg.norm(W8))

def avg_pred9(x):
    return binary_step((np.dot(W9,x) + bias)/ np.linalg.norm(W9))

correct_predictions = [0] * 10

for i in range(len(test)):
    x, true_label_vec = test[i]
    true_label = np.argmax(true_label_vec)

    avg0 = avg_pred0(x)
    avg1 = avg_pred1(x)
    avg2 = avg_pred2(x)
    avg3 = avg_pred3(x)
    avg4 = avg_pred4(x)
    avg5 = avg_pred5(x)
    avg6 = avg_pred6(x)
    avg7 = avg_pred7(x)
    avg8 = avg_pred8(x)
    avg9 = avg_pred9(x)

    if((avg0 == 1 and true_label == 0) or (avg0 == 0 and true_label != 0)):
        correct_predictions[0]+=1
    if((avg1 == 1 and true_label == 1) or (avg1 == 0 and true_label != 1)):
        correct_predictions[1]+=1
    if((avg2 == 1 and true_label == 2) or (avg2 == 0 and true_label != 2)):
        correct_predictions[2]+=1
    if((avg3 == 1 and true_label == 3) or (avg3 == 0 and true_label != 3)):
        correct_predictions[3]+=1
    if((avg4 == 1 and true_label == 4) or (avg4 == 0 and true_label != 4)):
        correct_predictions[4]+=1
    if((avg5 == 1 and true_label == 5) or (avg5 == 0 and true_label != 5)):
        correct_predictions[5]+=1
    if((avg6 == 1 and true_label == 6) or (avg6 == 0 and true_label != 6)):
        correct_predictions[6]+=1
    if((avg7 == 1 and true_label == 7) or (avg7 == 0 and true_label != 7)):
        correct_predictions[7]+=1
    if((avg8 == 1 and true_label == 8) or (avg8 == 0 and true_label != 8)):
        correct_predictions[8]+=1
    if((avg9 == 1 and true_label == 9) or (avg9 == 0 and true_label != 9)):
        correct_predictions[9]+=1 

for i in range(10):
    print(f"{i}: {(correct_predictions[i])/(len(test))}")

def res_vec(x):
    res = [0] * 10
    res2 = []
    res2.append((np.dot(W0,x) + bias2)/ np.linalg.norm(W0))
    res2.append((np.dot(W1,x) + bias2)/ np.linalg.norm(W1))
    res2.append((np.dot(W2,x) + bias2)/ np.linalg.norm(W2))
    res2.append((np.dot(W3,x) + bias2)/ np.linalg.norm(W3))
    res2.append((np.dot(W4,x) + bias2)/ np.linalg.norm(W4))
    res2.append((np.dot(W5,x) + bias2)/ np.linalg.norm(W5))
    res2.append((np.dot(W6,x) + bias2)/ np.linalg.norm(W6))
    res2.append((np.dot(W7,x) + bias2)/ np.linalg.norm(W7))
    res2.append((np.dot(W8,x) + bias2)/ np.linalg.norm(W8))
    res2.append((np.dot(W9,x) + bias2)/ np.linalg.norm(W9))
    ma = 0
    ii = 0
    for y in range(10):
        if(res2[y] > ma):
            ma = res2[y]
            ii = y
    
    res[ii]=1
    # if avg_pred0(x) == 1:
    #     res[0] += 1

    # if avg_pred1(x) == 1:
    #     res[1] += 1 
    
    # if avg_pred2(x) == 1:
    #     res[2] += 1
    
    # if avg_pred3(x) == 1:
    #     res[3] += 1

    # if avg_pred4(x) == 1:
    #     res[4] += 1

    # if avg_pred5(x) == 1:
    #     res[5] += 1

    # if avg_pred6(x) == 1:
    #     res[6] += 1

    # if avg_pred7(x) == 1:
    #     res[7] += 1

    # if avg_pred8(x) == 1:
    #     res[8] += 1

    # if avg_pred9(x) == 1:
    #     res[9] += 1

    return res 

correct_prediction = 0
TP = 0
FP = 0
FN = 0

for i in range(len(test)):
    x, true_label_vec = test[i]
    true_label = np.argmax(true_label_vec)

    avg = res_vec(x)

    if((avg[0] == 1 and true_label == 0)):
        TP+=1
        correct_prediction+=1
    if((avg[1] == 1 and true_label == 1)):
        TP+=1
        correct_prediction+=1
    if((avg[2] == 1 and true_label == 2)):
        TP+=1
        correct_prediction+=1
    if((avg[3] == 1 and true_label == 3)):
        TP+=1
        correct_prediction+=1
    if((avg[4] == 1 and true_label == 4)):
        TP+=1
        correct_prediction+=1
    if((avg[5] == 1 and true_label == 5)):
        TP+=1
        correct_prediction+=1
    if((avg[6] == 1 and true_label == 6)):
        TP+=1
        correct_prediction+=1
    if((avg[7] == 1 and true_label == 7)):
        TP+=1
        correct_prediction+=1
    if((avg[8] == 1 and true_label == 8)):
        TP+=1
        correct_prediction+=1
    if((avg[9] == 1 and true_label == 9)):
        TP+=1
        correct_prediction+=1 
    if((avg[0] == 0 and true_label == 0) or (avg[1] == 0 and true_label == 1) or (avg[2] == 0 and true_label == 2) or (avg[3] == 0 and true_label == 3) or (avg[4] == 0 and true_label == 4) or (avg[5] == 0 and true_label == 5) or (avg[6] == 0 and true_label == 6) or (avg[7] == 0 and true_label == 7) or (avg[8] == 0 and true_label == 8) or (avg[9] == 0 and true_label == 9)):
        FP+=1 
    if((avg[0] == 1 and true_label != 0) or (avg[1] == 1 and true_label != 1) or (avg[2] == 1 and true_label != 2) or (avg[3] == 1 and true_label != 3) or (avg[4] == 1 and true_label != 4) or (avg[5] == 1 and true_label != 5) or (avg[6] == 1 and true_label != 6) or (avg[7] == 1 and true_label != 7) or (avg[8] == 1 and true_label != 8) or (avg[9] == 1 and true_label != 9)):
        FN+=1

print(correct_prediction/(len(test))) 

precision = TP/(TP+FP)
recall = TP/(TP+FN)

avg_matrices = []
for digit in range(10):
    avg_digit = average_digit(train, digit)
    avg_matrices.append(avg_digit.flatten())

# Функция для получения логитов модели
def get_model_logits(x, avg_matrices):
    x_flat = x.flatten()
    logits = []
    for avg_digit in avg_matrices:
        distance = np.linalg.norm(x_flat - avg_digit)
        logits.append(-distance)  # Отрицательное расстояние = схожесть
    return np.array(logits)

# Выбираем по 100 примеров каждого класса для визуализации (как в начале)
X_model_sne = []
X_model_sne_label = []

for i in range(10):
    count = 0
    vec_logits = []
    for y in range(len(test)):  # Используем тестовые данные
        x, label_vec = test[y]
        label = np.argmax(label_vec)
        if(label == i):
            logits = get_model_logits(x, avg_matrices)
            vec_logits.append(logits)
            X_model_sne_label.append(i)
            count += 1
            if(count == 30):  # По 100 примеров каждого класса
                break
    X_model_sne.append(vec_logits) 

# Преобразуем в плоский формат
X_model_flat = []
X_model_labels_flat = []

for digit in range(10):
    for logits_vec in X_model_sne[digit]:
        X_model_flat.append(logits_vec)
        X_model_labels_flat.append(digit)

X_model_flat = np.array(X_model_flat)
X_model_labels_flat = np.array(X_model_labels_flat)

# Применяем t-SNE к логитам модели
print("Применение t-SNE к логитам модели...")
tsne_model = TSNE(n_components=2, 
                 random_state=42, 
                 perplexity=30, 
                 learning_rate=50, 
                 max_iter=1000)

X_model_tsne_result = tsne_model.fit_transform(X_model_flat)

# Визуализация результатов
plt.figure(figsize=(12, 8))
colors = ['red', 'blue', 'green', 'orange', 'purple', 
          'brown', 'pink', 'gray', 'olive', 'cyan']

for digit in range(10):
    mask = X_model_labels_flat == digit
    plt.scatter(X_model_tsne_result[mask, 0], X_model_tsne_result[mask, 1], 
                c=colors[digit], label=str(digit), 
                alpha=0.7, s=50, edgecolors='black', linewidth=0.5)

plt.title('t-SNE визуализация логитов модели\n(по 100 изображений каждого класса)', fontsize=14)
plt.xlabel('t-SNE компонента 1', fontsize=12)
plt.ylabel('t-SNE компонента 2', fontsize=12)
plt.legend(title='Цифры', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()


    

     
    











