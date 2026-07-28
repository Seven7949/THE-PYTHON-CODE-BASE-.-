# Problem: Create a decorator that measures execution time.
import time
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(time.time() - start)
        return result
    return wrapper
@timer
def sample():
    return sum(range(1000))
print(sample())
