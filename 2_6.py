with open('file.txt', 'r') as file:
    content = file.read()
    tr = content.split(' ')
    stroki = 1
    bykvi = 0
    slova = 0
    for i in tr:
        if i.find('\n') != -1:
            stroki+=1
            u = i.split('\n')
            slova+=2
            for y in u:
                bykvi += len(y)
        else:
            slova+=1
            bykvi+=len(i)
    print(stroki, bykvi, slova)