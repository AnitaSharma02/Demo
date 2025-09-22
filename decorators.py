import time

def execution_time_decorator(func):
    def wrapper(*args, **kwargs):  # * for unlimited arguments  k for key arguments
        start_time = time.time()
        print(f"{func.__name__} Starting execution of {func.__name__}...")
        result= func(*args, **kwargs) 
        end_time = time.time()
        print(f"{func.__name__} Finished execution of {func.__name__}.")
        return result
    return wrapper

@execution_time_decorator   #decorator applied
def example_function(n):
    time.sleep(n)  # Simulating a function that takes 2 seconds to execute
    print("Function executed.")


example_function(2)

#----------------------------------------------
def debug(funct):
    def wrapper(*args, **kwargs):
        args_val =', '.join(str(arg) for arg in args)
        kwargs_val = ', '.join(f"{k}={v}" for k, v in kwargs.items())
        result= funct(*args, **kwargs)
        print(f"Function {funct.__name__} with args {args_val} and {kwargs_val} returned {result}")
        return result   
    return wrapper

@debug  #decorator applied
def greet(name,greeting="Hello"):
    return f"Hello, {name}!" + f" {greeting}"

greet("Alice")  # Uses default greeting
greet("Bob", greeting="Hi")  # Overrides default greeting

#----------------------------------------------
def cache(func):
    cache_value={}
    def wrapper(*args):
        if(args in cache_value):
            print(f"Fetching from cache {args}")
            return cache_value[args]
        result= func(*args) 
        print(f"Caching result for {result}")
        cache_value[args]= result
        return result
    return wrapper


@cache  #decorator applied
def long_rinning_func(a,b):
    time.sleep(4)  # Simulating a function that takes 2 seconds to execut   
    return a + b

print(long_rinning_func(3,4))  # First call, should take time
print(long_rinning_func(3,4))  # Second call, should fetch from cache