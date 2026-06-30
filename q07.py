import functools
import time

def retry(times=4):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for i in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    time.sleep(1)
            raise last_exception
        return wrapper
    return decorator


# Example
@retry(times=3)
def test():
    print("Trying...")
    raise ValueError("Fail")

# test()