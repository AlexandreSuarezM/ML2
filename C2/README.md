


How to think those
look at the method
Make it go from method 
by definition 
Methds indented in the class
Inheritance vi super().  
Override functions with same name 
__name__ == main <- this one takes the complation program no import
if its from importa it takes the name of the file
__init__ allows to init the clas with the name 
class Plant()
	def __init__(self)

Plant(vars)
Movabble classes can add things 


for the  try: if does if not it catches error but doesnt kill program
keeps going 
until except catches 
raise re raises an error 





How to think those
look at the method
Make it go from method 
by definition 
Methds indented in the class
Inheritance vi super().  
Override functions with same name 
__name__ == main <- this one takes the complation program no import
if its from importa it takes the name of the file
__init__ allows to init the clas with the name 
class Plant()
	def __init__(self)

Plant(vars)
Movabble classes can add things 


for the  try: if does if not it catches error but doesnt kill program
keeps going 
until except catches 
raise re raises an error 

Object oriented 
wich means we create objects 
Class creation 
what is a class and variables
Python aritmetic
function definition
inside a class those are linked to the class and called method
to call them Class.method()
a class can inherit another class
	this allows to acces all methods and varaibles defined 
	just wirth super() call 
	override also takes over fucntions in the father

try:
except:
Use try something in case it fails 
raise exception of type
and do alternative

Python Built-in Exceptions
Exception	When it occurs
ValueError	A value has an inappropriate value for an operation.
TypeError	An operation receives an incompatible data type.
ZeroDivisionError	Division or modulo by zero.
IndexError	A sequence index is outside its valid range.
KeyError	A dictionary key does not exist.
NameError	A variable or name is not defined.
FileNotFoundError	A requested file cannot be found.
AttributeError	An object does not have the requested attribute.
ImportError	An import operation cannot load a module or name.
OSError	An operating-system-related operation fails.
Quick Examples
python

Try and except  is when a fucntion will raise an error 
Normally im used to set the guards on functions 
So wenever i check for errors i make them go 
In some functions the function return will raise an error 
So we use try and excepts 
Altho surty coding is advised with conditionals 
Example (for understanding)
file =open("a.txt", "r") 
in C this error returns NULL
but in Python it returns an error 
Like file problem 
this is probalby because python takes the C code ahs parsing and takes the error from the C code 
So python gets a string instead of getting acces to the NULL 
Thats when we use the try and except
But in reality 
1. Python calls open("a.txt", "r").

2. CPython's underlying implementation performs the file operation using lower-level system functionality (which is implemented in C and interacts with the operating system).

3. The operating system attempts to open the file.

4. If the operation fails, the operating system reports an error, typically through an error code such as ENOENT (file not found).

5. CPython receives that failure information and translates it into a Python exception.

6. Python creates an exception object of the appropriate class, for example FileNotFoundError.

7. Python raises that exception.

8. Your try/except can catch it.

# ValueError
int("hello")

# TypeError
"hello" + 10

# ZeroDivisionError
10 / 0

# IndexError
[10, 20, 30][5]

# KeyError
{"name

python -m pydoc ValueError
python -m pydoc builtins

Ex:
Value error good type wrong value 



try
	tryes this
	if error it does not kill the program it raises a error
Except
	absorbs the error and executes this

Raise generate the error 

Tipes exist 



try 
expect
raise
tieps
customs
as 
print
__main 
etc



do the readme
answer the tools 
do also the 1 
and keep going 
