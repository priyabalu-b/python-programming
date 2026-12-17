#feature in Python that automatically manages resources and ensures proper cleanup after they are used
#with  keyword provided by python

with open("student.txt", "w") as file:
    file.write("Hello Python")
print("File operation completed")

#__enter__()&___exit__()
class MyContext:
    def __enter__(self):
        print("Entering context")
        return self
    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting context")
with MyContext():
    print("Inside context")
    #contextlib for cobtext manager
    from contextlib import contextmanager
@contextmanager
def my_context():
    print("Starting")
    try:
        yield
    finally:
        print("Cleaning up")
with my_context():
    print("Working")