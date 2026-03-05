def square(x: int | float) -> int | float:
    """This function returns the square of the argument"""
    return x ** 2 
    
def pow(x: int | float) -> int | float:
    """This function returns the exponentiation of the argument itself"""
    return x ** x

def outer(x: int | float, function) -> object:
    
    count = 0
    """In `count` we store how many times the inner function `inner` is called.
    It's not necessary for the exercise, but it will be useful for testing how
    a closure works. However, from the tester you cannot directly access
    `count` because `count` lives inside the `outer` closure. It's not global.
    It's not an attribute of the object. It's encapsulated. To print it and see
    the effect of a closure, we could print `count` inside `inner`:
    def inner() -> float:
        nonlocal count, result
        result = function(result)
        count += 1
        print(f"count: {count}")
        return result
    or that inner returns result and count at the end: return result, count"""
    result = x  # guarda el resultado, que empieza siendo x
    def inner() -> float:
        """`inner()` executes every time you call it, and `outer()` creates a
        function with memory (a closure) and uses that memory to count how many
        times `inner()` has been called and apply a function cumulatively.
        Each call to `inner()` depends on the previous calls. """
        nonlocal count, result
        # para que las variables dentro de inner se modifiquen también en outer
        """It allows you to modify outer variables. Without this, count and
        result would be local to inner. This creates a closure
        (a function with memory)."""
        result = function(result)
        count += 1
        return result

    return inner
