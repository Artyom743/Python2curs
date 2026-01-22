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
        return self.value == other.value
    
    def __ne__(self, other):
        """ Неравенство """
        return self.value != other.value
    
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

item = Item()
item += 2
print(item)
print(item >= 3)
