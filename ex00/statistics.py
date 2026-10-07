from typing import Any


def ft_mean(values: list[float]) -> float:
    """Return the arithmetic mean of the values."""
    return sum(values) / len(values)


def ft_median(values: list[float]) -> float:
    """Return the median of the values."""
    ordered = sorted(values)
    size = len(ordered)
    middle = size // 2
    if size % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


def ft_percentile(values: list[float], fraction: float) -> float:
    """Return a percentile with linear interpolation between two ranks."""
    ordered = sorted(values)
    position = fraction * (len(ordered) - 1)
    lower = int(position)
    upper = min(lower + 1, len(ordered) - 1)
    weight = position - lower
    return ordered[lower] * (1 - weight) + ordered[upper] * weight


def ft_quartile(values: list[float]) -> list[float]:
    """Return the first and the third quartile of the values."""
    return [float(ft_percentile(values, 0.25)),
            float(ft_percentile(values, 0.75))]


def ft_var(values: list[float]) -> float:
    """Return the population variance of the values."""
    mean = ft_mean(values)
    return sum((value - mean) ** 2 for value in values) / len(values)


def ft_std(values: list[float]) -> float:
    """Return the population standard deviation of the values."""
    return ft_var(values) ** 0.5


def ft_statistics(*args: Any, **kwargs: Any) -> None:
    """Print the statistic asked by every keyword argument.

    Every value of kwargs names a statistic to compute over args. An
    empty args prints ERROR once per keyword argument. A value that
    names no known statistic prints nothing.
    """
    operations = {
        "mean": ft_mean,
        "median": ft_median,
        "quartile": ft_quartile,
        "std": ft_std,
        "var": ft_var,
    }
    values = list(args)
    for name in kwargs.values():
        try:
            print(f"{name} : {operations[name](values)}")
        except KeyError:
            continue
        except (ZeroDivisionError, IndexError, TypeError):
            print("ERROR")


def main() -> None:
    """Show the statistics over a few sets of values."""
    ft_statistics(1, 42, 360, 11, 64,
                  toto="mean", tutu="median", tata="quartile")
    print("-----")
    ft_statistics(5, 75, 450, 18, 597, 27474, 48575,
                  hello="std", world="var")
    print("-----")
    ft_statistics(5, 75, 450, 18, 597, 27474, 48575,
                  ejfhhe="heheh", ejdjdejn="kdekem")
    print("-----")
    ft_statistics(toto="mean", tutu="median", tata="quartile")


if __name__ == "__main__":
    main()
