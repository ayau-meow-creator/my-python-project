def add (a,b):
    return a+b

def sub (a,b):
    return  a-b

def mult(a,b):
    return a*b

def divide(a,b):
    if b==0:
        raise ValueError(" нөлге бөлуге болмайды")
    return a/b

