from dataclasses import dataclass

from psycopg2 import connect  # pyright: ignore[reportMissingModuleSource]
from psycopg2.extensions import connection  # pyright: ignore[reportMissingModuleSource]


@dataclass
class Game:
    id: int
    studio_id: int
    publisher_id: int | None = None
    name: str = ""
    description: str = ""

    @staticmethod
    def from_row(row) -> Game:
        id = row.get("id")
        studio_id = row.get("studio_id")
        publisher_id = row.get("publisher_id")
        name = row.get("name")
        description = row.get("description")
        return Game(id, studio_id, publisher_id, name, description)


@dataclass
class Achivements:
    id: int
    game_id: int
    icon: str | None
    description: str | None


@dataclass
class GameArt:
    game_id: int
    header: str
    icon: str
    capsule: str


@dataclass
class Publisher:
    id: int
    name: str
    description: str


@dataclass
class DeveloperStudio:
    id: int
    name: str
    description: str


class GridDataAccess:
    @staticmethod
    def connect() -> connection:
        return connect(
            user="postgres", password="ufc123", host="localhost", database="games-grid"
        )

    def list_all_games(self) -> list[Game]:
        result = list[Game]()
        with self.connect() as client, client.cursor() as cursor:
            cursor.execute("select * from games")
            for row in cursor.fetchall():
                print(row)
                result.append(Game.from_row(row))
        return result


def main() -> None:
    access = GridDataAccess()
    access.list_all_games()
