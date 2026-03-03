
i=1
while i<=10:
    j=1
    while j<=10:
        print('\t',i*j,end='')

        j+=1
    print('')
    i+=1


'''






def drawPattern(a, b):
    for x in range(0, a):
        for y in range(0, b):
            print(' * ', end='')
        print('')


drawPattern(4, 8)


def drawPattern(n):
    for x in range(0, n):
        for y in range(0, n):
            if x >= y:
                print(' * ', end='')
        print('')


drawPattern(6)'''