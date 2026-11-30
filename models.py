from dataclasses import dataclass, asdict


@dataclass
class Book:
    isbn: str
    title: str
    author: str
    copies: int
    available: int

    def to_dict(self):
        return asdict(self)
