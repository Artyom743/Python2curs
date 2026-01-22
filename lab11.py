import random
import math

class Neuron:
    def __init__(self, weights=None):
        if weights is None:
            self._weights = [random.uniform(-0.5, 0.5), 
                           random.uniform(-0.5, 0.5), 
                           random.uniform(-0.5, 0.5)]
        else:
            self._weights = weights
        self._last_output = None
    
    def forward(self, x):
        z = (x[0] * self._weights[0]) + (x[1] * self._weights[1]) + self._weights[2]
        sigm = 1 / (1 + math.exp(-z))
        self._last_output = sigm
        return sigm
    
    def backward(self, x, loss):
        sigm = self._last_output
        proizv_sigm = sigm * (1 - sigm)
        local_gradient = loss * proizv_sigm
        
        self._weights[0] -= 0.05 * (local_gradient * x[0])
        self._weights[1] -= 0.05 * (local_gradient * x[1])
        self._weights[2] -= 0.05 * local_gradient

        return [local_gradient, local_gradient]

class Model:
    def __init__(self, h1, h2, o):
        self._h1 = h1
        self._h2 = h2
        self._o = o
        self._last_h_outputs = None
    
    def forward(self, x):
        h1_out = self._h1.forward(x)
        h2_out = self._h2.forward(x)
        self._last_h_outputs = [h1_out, h2_out]
        prediction = self._o.forward(self._last_h_outputs)
        return prediction
    
    def backward(self, x, loss):
        h1_h2_grad = self._o.backward(self._last_h_outputs, loss)
        
        grad_for_h1 = h1_h2_grad[0] * self._o._weights[0]
        grad_for_h2 = h1_h2_grad[1] * self._o._weights[1]
        
        
        self._h1.backward(x, grad_for_h1)
        self._h2.backward(x, grad_for_h2)


h1 = Neuron()
h2 = Neuron()
o = Neuron()

model = Model(h1, h2, o)

training_data = [
    ([0, 0], 0),
    ([0, 1], 1),
    ([1, 0], 1),
    ([1, 1], 0)
]
for epoch in range(100000):
    total_error = 0
    for x, labe in training_data:
        y = model.forward(x)
        err = y - labe
        total_error += err ** 2
        model.backward(x, err)
    
    if epoch % 1000 == 0:
        print(f"Эпоха {epoch}, средняя ошибка: {total_error/4:.6f}")

test_data = [
    ([0, 0], 0),
    ([0, 1], 1),
    ([1, 0], 1),
    ([1, 1], 0)
]

for x, labe in test_data:
    y = model.forward(x)
    print(f"Вход: {x}, Получили: {y}, Ожидаем: {labe}")