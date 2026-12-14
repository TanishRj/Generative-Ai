# Importing wraps from functools
from functools import wraps

# Creating a decorator
def log_activity(func):
    @wraps(func)
    # Accepting arguments and keywords
    def wrapper(*args, **kwargs):
        print(f"Calling: {func.__name__}")
        # Storing result
        result = func(*args, **kwargs)
        print(f"Finished: {func.__name__}")
        return result
    return wrapper 

@log_activity
def making_coffee(type):
    print(f"Making {type} coffee")

making_coffee("Strong")