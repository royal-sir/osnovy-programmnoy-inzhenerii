class protein:
    def __init__(self, org, chain):
#        self.name = name 
        self.org = org #
        self.chain = chain #

def sep(file_s): # функция собирает и сортирует данные из входного файла
    with open(file_s, 'r') as sequences_0:
        list = sequences_0.read()
    proteins={}
    for grup in list.split("\n"):
        if not grup:         # если строка пустая — пропускаем
            continue
        grup = grup.split("\t") 
        n = 3 
        acid = grup[2] # часть в которой содержится цепочка аминокислот
        while any(lit.isdigit() for lit in acid): # цикл выоплняется если в цепочке есть хоть одна цифра
            place = acid.find(str(n)) # место на котором стоит цтфра
            if place == -1: # если не найдено
                int(n) 
                n +=1 # следующая цифра
            else:
                acid = acid.replace(str(n) + acid[place + 1], acid[place + 1] * n) # заменяется пара (n + след символ) на колво n символов
            
        proteins[grup[0]] = protein(grup[1], acid) 
    return proteins

def search(file_g, seq): # функция поиска
    with open(file_g, 'a') as genedata:
        print("search", seq, sep="\t", file=genedata)
        print(F'{"organism":30}', "protein", file=genedata)
        x = 0 # колво найденных белков
        for name in proteins:
            protein = proteins[name].chain
            if protein.find(seq) > -1: # если найдена послед
                print(f"{proteins[name].org:30}", name, file=genedata)
                x += 1
        if x == 0:
            genedata.write("NOT FOUND\n")
        print('-' * 80, file=genedata)

def diff(file_g, protein1, protein2): # функция сравнения
    with open(file_g, 'a') as genedata:
        print("diff", protein1, protein2, sep="\t", file=genedata)
        genedata.write("amino-acids difference:\n")
        if protein1 not in proteins and protein2 not in proteins: # если ни один из белков не в файле
            print("MISSING:", protein1, protein2, sep='\t', file=genedata)
        elif protein1 not in proteins: # если первый белок не в файле
            print("MISSING:", protein1, sep='\t', file=genedata)
        elif protein2 not in proteins: # если второй белок не в файле
            print("MISSING:", protein2, sep='\t', file=genedata)
        else: # если белки есть
            prot1 = proteins[protein1].chain # цепочка аминокислот
            prot2 = proteins[protein2].chain
            x = 0 # счетчик отличий

            if len(prot1) > len(prot2): # длинна меньшей цепочки
                n = len(prot2)
            else:
                n = len(prot1)

            for i in range(n):
                if prot1[i] != prot2[i]: # сравнивает каждую аминокислоту по очереди
                    x += 1
            x += abs(len(prot2) - len(prot1)) # добавляет число "лишних" символов
            genedata.write(str(x) + '\n')
        print('-' * 80, file=genedata)

def mode(file_g, protein): # функция подсчета
    with open(file_g, 'a') as genedata:
        print("mode", protein, sep="\t", file=genedata)
        genedata.write("amino-acid occurs:\n")
        if protein not in proteins: # есть ли белок в файле
            print("MISSING:", protein, sep='\t', file=genedata)
        else:
            counts = {}
            prot = proteins[protein].chain # цепочка аминокислот
            for i in range(len(prot)): # перебор каждой аминокислоты
                counts[prot[i]] = counts.get(prot[i], 0) + 1
            rep = None # чаще повт.
            for lit in counts:
                if rep == None:
                    rep = lit
                elif counts[lit] == counts[rep] and lit < rep: # если одинаковое колво повторений и аминокисл. идет первее в алф.
                    rep = lit                
                elif counts[lit] > counts[rep]:
                    rep = lit
            print(f"{rep:10}", counts[rep], file=genedata)
        print('-' * 80, file=genedata)

 
def fin(file_c, file_g): # финальная функция
    with open(file_g, 'a') as genedata:
        genedata.write('Zhilinskaya Diana\n')
        genedata.write('Genetic Searching\n')
        print('-' * 80, file=genedata)
    with open(file_c, 'r') as commands_0:
        
        c = 1 # нумерация
        list = commands_0.read()
        for grup in list.split("\n"):
            if not grup:         # если строка пустая — пропускаем
                continue
            grup = grup.split("\t")
            with open(file_g, 'a') as genedata:
                genedata.write(F'{c:0>3}\t')
            if len(grup) == 3: # если данные состоят из 3 частей это функция сравнения
                diff(file_g, grup[1], grup[2])
            if len(grup) == 2:
                if grup[0] == 'search':
                    n = 3
                    acid = grup[1]
                    while any(lit.isdigit() for lit in acid): # расшифровка
                        place = acid.find(str(n))
                        if place == -1:
                            int(n) 
                            n +=1
                        else:
                            acid = acid.replace(str(n) + acid[place + 1], acid[place + 1] * n)
                                
                    search(file_g, acid)
                else:
                    mode(file_g, grup[1])
            c+=1


with open('genedata.0.txt', 'w') as genedata:
    pass

proteins = sep('sequences.0.txt')
fin('commands.0.txt', 'genedata.0.txt')

with open('genedata.1.txt', 'w') as genedata:
    pass

proteins = sep('sequences.1.txt')
fin('commands.1.txt', 'genedata.1.txt')

with open('genedata.2.txt', 'w') as genedata:
    pass

proteins = sep('sequences.2.txt')
fin('commands.2.txt', 'genedata.2.txt')

    



