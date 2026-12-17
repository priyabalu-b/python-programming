#decarators
def my_decorator(func):
    def wrapper():
        print("Before function execution")
        func()
        print("After function execution")
    return wrapper
@my_decorator
def say_hello():
    print("Hello Python!")
say_hello()

#decarators with func with arguments(*args&*kwargs-keyword args)
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Function started")
        result = func(*args, **kwargs)
        print("Function completed")
        return result
    return wrapper
@my_decorator
def add(a, b):
    return a + b
print(add(10, 20))

#decarator with multiple func

def welcome_decorator(func):
    def wrapper():
        print("Welcome!")
        func()
    return wrapper
@welcome_decorator
def student():
    print("I am a student")
@welcome_decorator
def teacher():
    print("I am a teacher")
student()
teacher()

#example program#

def login_required(func):
    def wrapper(is_logged_in):
        if is_logged_in:
            return func()
        else:
            print("Please login first")
    return wrapper
@login_required
def dashboard():
    print("Welcome to Dashboard")
dashboard(True)
dashboard(False)