from dataclasses import dataclass
from typing import Any


class NullType:
    pass


NULL = NullType()


@dataclass
class Game:
    id: int
    studio_id: int
    publisher_id: int | None = None
    name: str = ""
    description: str = ""

    @staticmethod
    def from_row(row: tuple[Any, ...] | None) -> Game | None:
        if row is None or len(row) < 5:
            return None

        id = row[0]
        studio_id = row[1]
        publisher_id = row[2]
        name = row[3]
        description = row[4]
        return Game(id, studio_id, publisher_id, name, description)

    def __str__(self) -> str:
        return f'Game {self.id} "{self.name}":\n\tdescription: {self.description}\n\tstudio id: {self.studio_id}\n\tpublisher id: {self.publisher_id}\n\t'


@dataclass
class Achivements:
    id: int
    game_id: int
    icon: str | None
    description: str | None

    @staticmethod
    def from_row(row: tuple[Any, ...] | None) -> Achivements | None:
        if row is None or len(row) < 4:
            return None
        return Achivements(row[0], row[1], row[2], row[3])

    def __str__(self) -> str:
        return f"Achievement {self.id} (game {self.game_id}):\n\tdescription: {self.description}\n\ticon: {self.icon}\n\t"


@dataclass
class GameArt:
    game_id: int
    header: str
    icon: str
    capsule: str

    @staticmethod
    def from_row(row: tuple[Any, ...] | None) -> GameArt | None:
        if row is None or len(row) < 4:
            return None
        return GameArt(row[0], row[1], row[2], row[3])

    def __str__(self) -> str:
        return f"GameArt (game {self.game_id}):\n\theader: {self.header}\n\ticon: {self.icon}\n\tcapsule: {self.capsule}\n\t"


@dataclass
class Publisher:
    id: int
    name: str
    description: str

    @staticmethod
    def from_row(row: tuple[Any, ...] | None) -> Publisher | None:
        if not row:
            return None
        return Publisher(row[0], row[1], row[2])

    def __str__(self) -> str:
        return (
            f'Publisher {self.id} "{self.name}":\n\tdescription: {self.description}\n\t'
        )


@dataclass
class DeveloperStudio:
    id: int
    name: str
    description: str

    @staticmethod
    def from_row(row: tuple[Any, ...] | None) -> DeveloperStudio | None:
        if not row:
            return None
        return DeveloperStudio(row[0], row[1], row[2])

    def __str__(self) -> str:
        return f'Studio {self.id} "{self.name}":\n\tdescription: {self.description}\n\t'
