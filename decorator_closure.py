'''
usage of closure:
1)used in decorators
2)access control
3)caching

-1)DECORATOR-a decorator is a function that modifies the behaviour of another function
without changing its code.
A decorator is a function that:
-takes another function as input
-adds extra behaviour
-returns a new function
-STEPS TO DEFINE A DECORATOR
1)define a nested function
2)outer function shud take 1 parameter which accepts a function passed as argument
3)decorator logic should be inside the inner function
4)the outer function should return the inner function reference

NOTE:
1)the outerfunctionname usually can be named as decorator and innerfunctionname can be named
as wrapper.
2)the no of parameters in the function to be decorated must be same with the
inner/wrapper function.
'''
def decorator(fun):#1 fun accepts the original function to be decorated #hof
    def wrapper():#2 decorator logic should be written in wrapper function
        print("take a gift paper")#1 extra functionality
        fun()#gift() original function call
        print("put label to the gift")#2 extra functionality
    return wrapper#closure 4
def gift():#call back#original function to be decorated
    print("smiling buddha is selected as a gift")
gift=decorator(gift)#gift=wrapper-function aliasing
gift()#wrapper() 5)call using the name

print("____________decorator2________________")
def decorator(func):
    def wrapper(cost,bakery):
        print("cake should be round")
        print("add cherry on the cake")
        func(cost,bakery)
        print("add candle ")
    return wrapper
def bake_cake(cost,bakery):
    print(f"chocolate flavour {cost} in {bakery}")
bake_cake=decorator(bake_cake)
bake_cake(500,"soundarya_m bakery")

def decorator(func):
    def wrapper(*args):
        print("cake should be round")
        print("add cherry on the cake")
        func(*args)
        print("add candle ")
    return wrapper
@decorator
def bake_cake(*args):
    print(f"chocolate flavour  in {args}")
#bake_cake=decorator(bake_cake)
bake_cake("egg","soundarya_m bakery")
