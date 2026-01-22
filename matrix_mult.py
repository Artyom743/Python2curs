m1 = []
m2 = []
m_res = []
m1_str = 0
m1_stl = 0
m2_str = 0
m2_stl = 0
def read_file(m1, m2, m1_str, m1_stl, m2_str,m2_stl):
    with open('input.txt', 'r') as file:
        content = file.read()
        z = content.split("\n")
        flag = 0
        for i in z:
            if(i == ''):
                flag+=1
                continue
            if(flag == 0):
                m1_str += 1
                m1_stl = max(len(i.split(' ')),m1_stl)
                m1.append(list(i.split(' ')))
            else:
                m2_str += 1
                m2_stl = max(len(i.split(' ')),m2_stl)
                m2.append(list(i.split(' ')))
        if(m2_stl != m1_str or m2_str != m1_stl):
            raise ValueError
        else:
            return ["YES",m1_str,m1_stl, m2_str,m2_stl]

def matrix_mult(m1,m2,m1_str,m2_str,m_res):
    er = 0
    for i in range(m1_str):
        list = []
        for y in range(m1_str):
            sum = 0
            for z in range(m2_str):
                sum += (int(m1[i][z]) * int(m2[z][y]))
            list.append(sum)
        m_res.append(list)
def vivod(yesorno,res_matrix):
    with open('output.txt', 'w') as file:
        for i in range(len(res_matrix)):
            for y in range(len(res_matrix[i])):
                print(res_matrix[i][y],end = " ",file=file)
            print('',file=file)
        
        
try:
    tre = read_file(m1, m2, m1_str, m1_stl, m2_str,m2_stl)
    matrix_mult(m1,m2,tre[1],tre[3],m_res)
    vivod(tre[0],m_res) 
except ValueError:
    with open('output.txt', 'w') as file:
        file.write("Ne polychitsa")




    
