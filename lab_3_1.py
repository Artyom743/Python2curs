class Pupa:
    def __init__(self,count = 1):
        self.count = count
    
    def take_salary(self, plus):
        self.count = self.count + plus

    def do_work(self,filename1, filename2):
        with open(filename1,'r') as f:
            content = f.read()
            z = content.split('\n')
        with open(filename2,'r') as f2:
            content2 = f2.read()
            z2 = content2.split('\n')
        matrix1 = []
        for line in z:
            row = [int(x) for x in line.split()]
            matrix1.append(row)
        matrix2 = []
        for line in z2:
            row = [int(x) for x in line.split()]
            matrix2.append(row) 
        if len(matrix1) != len(matrix2):
            print(matrix1,matrix2)
            raise ValueError("Матрицы имеют разное количество строк")
    
        for i in range(len(matrix1)):
            if len(matrix1[i]) != len(matrix2[i]):
                raise ValueError(f"Строки {i+1} имеют разную длину")
            
        result = []
        for i in range(len(matrix1)):
            row = []
            for j in range(len(matrix1[i])):
                row.append(matrix1[i][j] + matrix2[i][j])
                print(matrix1[i][j] + matrix2[i][j],end=" ")
            print(" ")
            result.append(row)
    def get_salary(self):
        print(f"Зарплата пупы: {self.count}")
    
class Lupa:
    def __init__(self,count = 1):
        self.count = count
    
    def take_salary(self, plus):
        self.count = self.count + plus

    def do_work(self,filename1, filename2):
        with open (filename1,'r') as f:
            content = f.read()
            z = content.split('\n')
        with open(filename2,'r') as f2:
            content2 = f2.read()
            z2 = content2.split('\n')
        matrix1 = []
        for line in z:
            row = [int(x) for x in line.split()]
            matrix1.append(row)
    
        matrix2 = []
        for line in z2:
            row = [int(x) for x in line.split()]
            matrix2.append(row) 
        if len(matrix1) != len(matrix2):
            raise ValueError("Матрицы имеют разное количество строк")
    
        for i in range(len(matrix1)):
            if len(matrix1[i]) != len(matrix2[i]):
                raise ValueError(f"Строки {i+1} имеют разную длину")
            
        result = []
        for i in range(len(matrix1)):
            row = []
            for j in range(len(matrix1[i])):
                row.append(matrix1[i][j] - matrix2[i][j])
                print(matrix1[i][j] - matrix2[i][j],end=" ")
            print(" ")
            result.append(row)

    def get_salary(self):
        print(f"Зарплата лупы: {self.count}")
class Accountant(Pupa,Lupa):
    def give_salary(self, worker,plus):
        worker.take_salary(plus)

pupa = Pupa()
lupa = Lupa()
accountant = Accountant()
accountant.give_salary(lupa, 1500)
lupa.get_salary()
pupa.get_salary()
pupa.do_work("input3.txt","input2.txt")
lupa.do_work("input3.txt","input2.txt")
