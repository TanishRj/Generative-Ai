# New Cars function
def new_cars():
    yield "BMW"
    yield "Audi"
    yield "Mercedes"

# Old Cars function
def old_cars():
    yield "Hundai"
    yield "Maruti"
    yield "Honda"

# Yielding all values from both car function
def all_cars():
    yield from new_cars()
    yield from old_cars()

# Printing all values
for cars in all_cars():
    print(cars)

# Closing generators
def bike_showroom():
    try:
        while True:
            order = yield "Waiting for bike order"
    except:
        print("Showroom closed")

# Creating generator
# bike = bike_showroom()
# Starting generator
print(next(bike))
# Closing generator
bike.close()