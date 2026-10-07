import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """Return a random identifier of 15 lowercase letters."""
    return "".join(random.choices(string.ascii_lowercase, k=15))


@dataclass
class Student:
    """A student with a derived login and a generated identifier.

    The login and the identifier are not constructor arguments: they
    carry init=False, so passing them raises a TypeError. The dataclass
    decorator writes the __repr__, this class writes none.
    """

    name: str
    surname: str
    active: bool = True
    login: str = field(init=False)
    id: str = field(init=False, default_factory=generate_id)

    def __post_init__(self) -> None:
        """Build the login from the first letter of the name."""
        self.login = self.name[0].upper() + self.surname


def main() -> None:
    """Show a valid student and a rejected identifier argument."""
    print(Student(name="Edward", surname="agle"))
    try:
        Student(name="Edward", surname="agle", id="toto")
    except TypeError as error:
        print(f"TypeError: {error}")


if __name__ == "__main__":
    main()
