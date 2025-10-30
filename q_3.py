
a=10
print(f"This is a Global variable (a) : {a}  with id : {id(a)}\n")
def outer_func():
    b=20
    a=30
    print(f"Outer function having global variable after shadowing(a) :{a} having id : {id(a)}")
    print(f"Outer function having local variable (b) created inside the outer function having value : {b} having id : {id(b)}\n")

    def inner_func():
        global c
        c=50
        d=40
        nonlocal b
        print(f"Inner function before modifynig local variable (b) : {b} with id: {id(b)}")
        b+=10
        print(f"Inner function variable after mofiying the local variable , value of b: {b} having id: {id(b)}")
        print(f"Inner function having global variable c created inside inner function having value :{c} having id : {id(c)}")
        print(f"Inner function having local variable d created inside inner function having value: {d} having id : {id(d)}\n")
    inner_func()
    print(f"outer fuction's variable (b) value after modified in inner function : {b} with id : {id(b)}")
outer_func()
print(f"Global variable a : {a} with id: {id(a)}")
print(f"Global variable c which is created in inner function : {c} with id: {id(c)}")
    

