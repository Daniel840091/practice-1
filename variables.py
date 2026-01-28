#1
x = 17
y = "Daniel"
print("I am",y,"I`m",x)
#2
a = str(5)
b = int(5)
c = float(5)
print(a,b,c)
#3
g = 'string'
print(type(g))
#4
_myvariable,my_variable,variable = "Sugar","Salt","Pepper"
print(_myvariable)
print(my_variable)
print(variable)
print(_myvariable + my_variable + variable)
#5
def myfunc():
  global x
  x = "incredible"

myfunc()

print("KBTU is " + x)
