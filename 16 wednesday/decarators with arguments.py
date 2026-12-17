#decorator,wrapper,inner func
#repeat func
def repeat(times):
    def decorator(func):
        def wrapper():
            for i in range(times):
                func()
        return wrapper
    return decorator
@repeat(3)
def greet():
    print("Hello!")
greet()

#custom message

def message_decorator(message):
    def decorator(func):
        def wrapper():
            print(message)
            func()
        return wrapper
    return decorator
@message_decorator("Welcome to Python!")
def display():
    print("Learning Decorators")
display()