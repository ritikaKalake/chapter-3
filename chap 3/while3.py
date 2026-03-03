
#reverse number
no=int(input('Enter the digits : '))
rev=0
sum=0

while no >0:
    rem=no%10
    rev=rev*10+rem
    sum=sum+rem
    no //=10
print('Reverse no = ',rev)
print('Sum of digits = ',sum)

'''



#armstrong no

no=int(input('Enter the digits : '))
sum=0
p=no
while no >0:
    rem=no%10
    c=rem*rem*rem
    sum=sum+c
    no //=10
print('Sum of digits = ',sum)
if (p==sum):
    print('armstrong number')
else:
    print('not armstrong no')





#palindrom
no=int(input('Enter the digits : '))
rev=0
p=no
while no >0:
    rem=no%10
    rev=rev*10+rem
    no //=10
print('Reverse no = ',rev)
if p==rev:
    print('palindrm no')
else:
    print('not palindrom no')



#factorial no
no=int(input('Enter the digits : '))
f=1
i=1
while no >=i:

    f*=i
    print('factorial no=',f)
    i+=1






#fibonacci series
no=int(input('Enter the digits : '))
a=0
b=1
i=1

while no >=i:

    c=a+b
    print(c)
    a=b
    b=c
    i+=1
'''