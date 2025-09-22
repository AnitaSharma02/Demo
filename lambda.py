def add(a,b):
    return a + b

add_lambda = lambda a,b: a + b
print(add(2,3))
print(add_lambda(2,3))


#-- any number of arguments --
multiply = lambda *args: args[0] * args[1]
print(multiply(2,3))

def sum (*args, **kargs):
    total = 0
    for num in args:
        total += num
    for key in kargs:
        total += kargs[key]
    return total

print(sum(1,2,3,4,5))
print(sum(1,2,3,4,5, a=10, b=20))
print(sum(1,2,3,4,5, a=10, b=20, c=30))

def print_kargs(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}: {kwargs[key]}")
        #or
        print(f"{key}: {value}")

print_kargs(name="Alice", age=30, city="New York")

#--yield even num generator Functions in Python --

def even_num(n):
    for i in range(1,n+1,2):  # n+1 to include n and step 2 for even numbers
    #for i in range(n+1):  # n+1 to include n
        #if i % 2 == 0:
            yield i
evens = even_num(10)
print(next(evens))  # 2

# factorial-----------
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)  # recursive call
print(factorial(5))  # Output: 120
print(factorial(0))  # Output: 1


