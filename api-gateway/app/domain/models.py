from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    id: str
    title: str
    description: str = ""
