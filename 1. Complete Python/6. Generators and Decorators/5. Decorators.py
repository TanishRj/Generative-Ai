# Creating a function which takes a function as parameter (input)
def my_decorator(func):
    def wrapper():
        print("Before Function Runs")
        func()
        print("After Function Runs")
    return wrapper

# Calling decorator function before our main function
@my_decorator
def greet():
    print("Hello from decorator class")

greet()