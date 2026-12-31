import math


#1
print('#1')
e = float(input('e- '))
y = float(input('y- '))
h = float(input('h- '))
p = e**(y+5.5)+9.1*(h**3)
print(p)


#2
print('#2')
k = float(input('k- '))
p = float(input('p- '))
x = float(input('x- '))
d = float(input('d- '))
q = ((k+2.6*p*(math.sin(k)))**0.5)/(x-(d**3))
print(q)


#3
print('#3')
n = 8.1
b = float(input('b- '))#1.6
x = n**b+b**2
a = math.sin(x**2+b**2)
y = math.log(math.e, a)/math.log10(b**3)
print('y- ',y)
print('a- ',a)
print('x- ',x)


#4
print('#4')
x = 1.825
y=18.225
z=-3.298
a = abs(x**(y/x)-(y/x)**(1/3))
b = (y-x)*(y-(z/(y-x)))/(1+(y-x)**2)
print('a- ',a)
print('b- ',b)