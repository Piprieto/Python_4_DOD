from typing import Any
"""We will create a decorator that limits how many times a function can be
called. Once the limit is exceeded, instead of executing it, it should print
an error. In the tester, we will indicate with an @ which function we want to
make a decorator and what functionality we are adding to it."""

def callLimit(limit: int):

    def callLimiter(function):
        """Decorator: receives the function to be decorated. Nothing is executed here yet,
        it's just being prepared"""
        count = 0
        def limit_function(*args: Any, **kwds: Any):
            """Wrapper: A function that replaces the original. It wraps the
            original function, decides whether to execute it or not, and adds
            extra behavior.In our case, it will only check if the limit has
            been exceeded, increment the counter, and call the original
            function. If the limit is exceeded, it will not execute the 
            unction and will display an error."""
            nonlocal count  # para poder modificar fuera el count
            if count < limit:
                count += 1
                return function(*args, **kwds)
            else:
                print(f"Error: {function} call too many times")

        return limit_function
    return callLimiter
