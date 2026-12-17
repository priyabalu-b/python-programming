#iterator iter() is a built-in function that creates an iterator from an iterable.
numbers = [10, 20, 30]
iterator = iter(numbers)
print(next(iterator))
print(next(iterator))
print(next(iterator))#next() is used to retrieve the next element from an iterator.


#stopiteration with try and except

numbers = [10, 20]
my_iterator = iter(numbers)
try:
    print(next(my_iterator))
    print(next(my_iterator))
    print(next(my_iterator))
except StopIteration:
    print("No more elements")