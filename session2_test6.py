def my_decorator(func):
    def wrapper():
        print("befor the function runs...")
        func()
        print("after the function runs...")
    return wrapper
@my_decorator
def say_hello():
    print("Hello world!")
say_hello()
