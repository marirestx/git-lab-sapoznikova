import random

a =[[random.randint(1,100) for i in range(4)] for j in range(4)]
b =[[random.randint(1,100) for i in range(4)] for j in range(4)]
c =[[random.randint(1,100) for i in range(4)] for j in range(4)]
d = [a,b,c]
f = open('lab15555.txt', 'w')

for e in d:
    for i in e:
        for j in i:
            f.write(str(j) + ' ')
        f.write('\n')
    f.write('\n')
f.close()
###

a1 =[]
b1 = []
c1 = []
k =1
with open('lab15555.txt', 'r') as g:
    for strr in  g:
        if strr.strip()== '':
            k += 1
        else:
            l = [int(x) for x in strr.split()]
            if k == 1:
                a1.append(l)
            elif k == 2:
                b1.append(l)
            elif k == 3:
                c1.append(l)

d1 = [a1,b1,c1]

f1 = open('15666.txt', 'w')

for e1 in d1:
    for i1 in e1:
        for j1 in i1:
            f1.write(str(j1) + ' ')
        f1.write('\n')
    f1.write('\n')


###
mas = []
for o in range(len(a1)):
    podmas = []
    for o1 in range(len(a1[o])):
        s = a1[o][o1] + b1[o][o1] + c1[o][o1]
        podmas.append(s)
    mas.append(podmas)
print(mas)

f1.write('MATRIX SUM' + '\n' * 2)

for podmas in mas:
    for el in podmas:
        f1.write(str(el) + ' ')
    f1.write('\n')
f1.close()