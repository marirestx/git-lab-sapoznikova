n = int(input())
dic = {}

for i in range(n):
    x = input()
    a, b = x.split(' - ')
    words = b.replace(',', ' ').split()
    for j in words:
        if j not in dic:
            dic[j] = [a]
        else:
            dic[j].append(a)


print(len(dic))

for x, y in sorted(dic.items()):
    y.sort()
    print(x, '-', ','.join(y))
