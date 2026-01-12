def allow_only_positive(func):
    def wrapper(*args, **kwargs):
        for arg in args:
            if isinstance(arg, (int, float)) and arg <= 0:
                raise ValueError("Only positive numbers are allowed")
        return func(*args, **kwargs)
    return wrapper
@allow_only_positive
def square(num):
    return num * num

print(square(5))    
print(square(-3))   
