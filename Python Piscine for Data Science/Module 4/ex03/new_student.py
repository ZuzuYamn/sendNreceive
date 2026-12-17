import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """Generate a random 15-character lowercase id."""
    return "".join(random.choices(string.ascii_lowercase, k=15))


@dataclass
class Student:
    """Represent a student with an auto-generated login and id."""

    name: str
    surname: str
    active: bool = True
    login: str = field(init=False)
    id: str = field(init=False)

    def __post_init__(self):
        """Build the login from name/surname and generate a random id."""
        self.login = self.name[0].upper() + self.surname.lower()
        self.id = generate_id()


def main():
    """Run the tester example from the subject."""
    student = Student(name="Edward", surname="agle")
    print(student)


if __name__ == "__main__":
    main()
