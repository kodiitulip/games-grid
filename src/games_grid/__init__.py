from dataclasses import dataclass
from typing import Any, TypeVar

from psycopg2 import connect  # pyright: ignore[reportMissingModuleSource]
from psycopg2.errors import DatabaseDropped, DatabaseError
from psycopg2.extensions import connection  # pyright: ignore[reportMissingModuleSource]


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
        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute("select * from games")
                result = [
                    g
                    for row in cursor.fetchall()
                    if (g := Game.from_row(row)) is not None
                ]
        except DatabaseError as err:
            print(f"Error with database: {err}")

        return result

    def list_games_by_id(self, id: int) -> Game | None:
        result: Game | None = None
        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute(f"select * from games where id = {id}")
                result = Game.from_row(cursor.fetchone())
        except DatabaseError as err:
            print(f"Error with database: {err}")

        return result

    def insert_game(self, game: Game):
        try:
            with self.connect() as client, client.cursor() as cursor:
                publisher_id = (
                    game.publisher_id if game.publisher_id is not None else "null"
                )
                cursor.execute(
                    f"insert into games (studio_id, publisher_id, name, description) values ({game.studio_id}, {publisher_id}, '{game.name}', '{game.description}')"
                )
                return cursor.rowcount == 1
        except DatabaseError as erro:
            print(f" Error in inserting Game: {erro}")
            return False

    def update_game(
        self,
        id: int,
        *,
        studio_id: int | None = None,
        publisher_id: int | NullType | None = None,
        name: str | None = None,
        description: str | None = None,
    ) -> bool:
        fields = {
            "studio_id": studio_id,
            "publisher_id": publisher_id,
            "name": name,
            "description": description,
        }
        updates = {k: v for k, v in fields.items() if v is not None}
        if not updates:
            return False

        set_clause = ", ".join(
            f"{col} = NULL" if v is NULL else f"{col} = %s"
            for col, v in updates.items()
        )
        values = [v for v in updates.values() if v is not NULL] + [id]
        sql = f"update games set {set_clause} where id = %s"

        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute(sql, values)
                return cursor.rowcount == 1
        except DatabaseError as erro:
            print(f" Error in updating Game: {erro}")
            return False


def main() -> None:
    access = GridDataAccess()
    test = Game(
        id=1, studio_id=1, publisher_id=None, name="Minecraft", description="Minecraft"
    )
    # print(access.insert_game(test))
    access.update_game(
        3, name="Vintage Story", description="Minecraft but really survival"
    )
    print(access.list_all_games())
