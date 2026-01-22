class Item:
    def __init__(self, count=3, max_count=16):
        self._count = count
        self._max_count = 16
        
    def update_count(self, val):
        if val <= self._max_count:
            self._count = val
            return True
        else:
            return False
        
    # Свойство объекта. Не принимает параметров кроме self, вызывается без круглых скобок
    # Определяется с помощью декоратора property
    @property
    def count(self):
        return self._count
    
    
    # Ещё один способ изменить атрибут класса
    @count.setter
    def count(self, val):
        self._count = val
        if val <= self._max_count:
            self._counts = val
        else:
            pass
    
    @staticmethod
    def static():
        print('I am function')
    
    @classmethod
    def my_name(cls):
        return cls.__name__
    @property
    def eatable(self):
        return super().eatable and self._ripe
    
    def __add__(self, num):
        """ Сложение с числом """
        return self.count + num
    
    def __mul__(self, num):
        """ Умножение на число """
        return self.count * num
    
    def __lt__(self, num):
        """ Сравнение меньше """
        return self.count < num
    
    def __len__(self):
        """ Получение длины объекта """
        return self.count
    
    def __eq__(self, other):
        """ Равенство """
        return self.count == other
    
    def __ne__(self, other):
        """ Неравенство """
        return self.count != other
    
    def __le__(self, other):
        """ Меньше или равно """
        return self.count <= other
    
    def __gt__(self, other):
        """ Больше """
        return self.count > other
    
    def __ge__(self, other):
        """ Больше или равно """
        return self.count >= other
    
    def __iadd__ (self, other):
        """ += """
        new = self._count + other
        if (0<= new <= self._max_count):
            self._count = new
        return self
    
    def __isub__ (self, other):
        """ -= """
        new = self._count - other
        if (0 <= new <= self._max_count):
            self._count = new
        return self 
        
    def __imul__ (self, other):
        """ *= """
        new = self._count - other
        if (0<= new <= self._max_count):
            self._count = new
        return self
    
    def __str__(self):
        """ Вызов как строки """
        return f"{self.count}"


class Fruit(Item):
    def __init__(self, ripe=True, **kwargs):
        super().__init__(**kwargs)
        self._ripe = ripe


class Food(Item):
    def __init__(self, saturation, name='Food', **kwargs):
        super().__init__(**kwargs)
        self._saturation = saturation
        self.name = name
        
    @property
    def eatable(self):
        return self._saturation > 0
    
class Grusha(Fruit, Food):
    def __init__(self, ripe, name = "Grusha", count=1, max_count=32, color='green', saturation=6):
        super().__init__(saturation=saturation, ripe=ripe, name=name, count=count, max_count=max_count)
        self._color = color
    
    @property
    def color(self):
        return self._color
    
class Apelsin(Fruit, Food):
    def __init__(self, ripe, name = "Apelsin", count=1, max_count=32, color='orange', saturation=5):
        super().__init__(saturation=saturation, ripe=ripe, name = name, count=count, max_count=max_count)
        self._color = color
    
    @property
    def color(self):
        return self._color
    
class Meat(Food):
    def __init__(self, name = "Meat", count=1, max_count=32, color='brown', saturation=15):
        super().__init__(saturation=saturation, name=name,count=count, max_count=max_count)
        self._color = color
    
    @property
    def color(self):
        return self._color 
    
class Soup(Food):
    def __init__(self, name = "Soup", count=1, max_count=32, color='green', saturation=20):
        super().__init__(saturation=saturation, name=name, count=count, max_count=max_count)
        self._color = color
    
    @property
    def color(self):
        return self._color

apelsin = Apelsin(True, color = "orange")
grusha = Grusha(True, color = "green")
meat = Meat()
soup = Soup()
print(apelsin.count)
print(grusha.count)
print(meat.count)
print(soup.color)

#3_4
class Inventory:
    def __init__(self, capacity=30):
        self.capacity = capacity
        self.items = [None] * capacity  # Создаем новый список каждый раз
    
    def append_food(self, food, index):
        if index < 0 or index >= self.capacity:
            raise IndexError("Индекс выходит за диапазон")
        if not isinstance(food, Food):
            raise TypeError("Можно добавлять только объекты класса Food")
        if self.items[index] != None:
            raise ValueError("Ячейка заполнена")
        self.items[index] = food
        return self
    
    def less_count(self, index, howmany):
        if index < 0 or index >= self.capacity:
            raise IndexError("Индекс вне диапазона")
        if self.items[index] !=  None:
            self.items[index].count -= howmany
            if self.items[index].count <= 0:
                self.items[index] = None
        return self
    
    def __str__(self):
        items_str = []
        for item in self.items:
            if isinstance(item, Food):
                items_str.append(f"{item.name}({item.count})")
            else:
                items_str.append("None")
        return ' '.join(items_str)


massive = Inventory()
massive.append_food(apelsin, 0)
massive.append_food(grusha, 1)
massive.less_count(0,1)
print(massive)

        