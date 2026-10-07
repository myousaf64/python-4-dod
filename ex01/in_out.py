def square(x: int | float) -> int | float:
    """Return the square of x."""
    return x * x


def pow(x: int | float) -> int | float:
    """Return x raised to the power of itself."""
    return x ** x


def outer(x: int | float, function) -> object:
    """Return a callable that applies function to its own last result.

    The first call applies function to x. Every later call applies
    function to the value the previous call returned, so the result
    accumulates without any global variable.
    """
    count = 0

    def inner() -> float:
        """Apply function once more and return the new value."""
        nonlocal count, x
        count += 1
        x = function(x)
        return x

    return inner


def main() -> None:
    """Show the accumulating behaviour of outer."""
    my_counter = outer(3, square)
    print(my_counter())
    print(my_counter())
    print(my_counter())
    print("---")
    another_counter = outer(1.5, pow)
    print(another_counter())
    print(another_counter())
    print(another_counter())


if __name__ == "__main__":
    main()
