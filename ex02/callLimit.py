from typing import Any


def callLimit(limit: int):
    """Return a decorator that blocks a function above a call limit.

    The counter lives in the closure of callLimit, so every decorated
    function keeps its own independent counter.
    """
    count = 0

    def callLimiter(function):
        """Wrap function so its number of calls stays under the limit."""

        def limit_function(*args: Any, **kwds: Any):
            """Call function while the limit allows it, else print an error."""
            nonlocal count
            if count >= limit:
                print(f"Error: {function} called too many times")
                return None
            count += 1
            return function(*args, **kwds)

        return limit_function

    return callLimiter


def main() -> None:
    """Show two functions with different call limits."""

    @callLimit(3)
    def f():
        """Print its own name."""
        print("f()")

    @callLimit(1)
    def g():
        """Print its own name."""
        print("g()")

    for _ in range(3):
        f()
        g()


if __name__ == "__main__":
    main()
