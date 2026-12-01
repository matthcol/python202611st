from dataclasses import dataclass


@dataclass
class Form:
    name: str | None = None

    def __str__(self) -> str:
        return self.name if self.name is not None else ''