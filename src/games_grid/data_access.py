from psycopg2 import connect  # pyright: ignore[reportMissingModuleSource]
from psycopg2.errors import DatabaseError  # pyright: ignore[reportMissingModuleSource]
from psycopg2.extensions import connection  # pyright: ignore[reportMissingModuleSource]

from games_grid.types import *  # pyright: ignore[reportMissingModuleSource]


class GridDataAccess:
    @staticmethod
    def connect() -> connection:
        return connect(
            user="postgres", password="ufc123", host="localhost", database="games-grid"
        )

    # Games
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
                cursor.execute("select * from games where id = %s", (id,))
                result = Game.from_row(cursor.fetchone())
        except DatabaseError as err:
            print(f"Error with database: {err}")
        return result

    def list_games_by_name(self, name: str) -> Game | None:
        result: Game | None = None
        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute("select * from games where name ilike %s", (name,))
                result = Game.from_row(cursor.fetchone())
        except DatabaseError as err:
            print(f"Error with database: {err}")
        return result

    def insert_game(
        self,
        name: str | None = None,
        description: str | None = None,
        studio_id: int | None = None,
        publisher_id: int | NullType | None = None,
    ):
        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute(
                    "insert into games (studio_id, publisher_id, name, description) values (%s, %s, %s, %s)",
                    (
                        studio_id,
                        publisher_id if publisher_id else None,
                        name,
                        description,
                    ),
                )
                return cursor.rowcount == 1
        except DatabaseError as err:
            print(f" Error in inserting Game: {err}")
            return False

    def update_game(
        self,
        id: int,
        *,
        studio_id: int | None = None,
        publisher_id: int | type[NullType] | None = None,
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

    def remove_game(self, id: int) -> bool:
        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute("delete from games where id = %s", (id,))
                return cursor.rowcount == 1
        except DatabaseError as erro:
            print(f" Error in updating Game: {erro}")
            return False

    # Publishers
    def list_all_publishers(self) -> list[Publisher]:
        result = list[Publisher]()
        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute("select * from publisher")
                result = [
                    p
                    for row in cursor.fetchall()
                    if (p := Publisher.from_row(row)) is not None
                ]
        except DatabaseError as err:
            print(f"Error with database: {err}")
        return result

    def list_publisher_by_id(self, id: int) -> Publisher | None:
        result: Publisher | None = None
        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute("select * from publisher where id = %s", (id,))
                result = Publisher.from_row(cursor.fetchone())
        except DatabaseError as err:
            print(f"Error with database: {err}")
        return result

    def insert_publisher(
        self, name: str | None = None, description: str | None = None
    ) -> bool:
        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute(
                    "insert into publisher (name, description) values (%s, %s)",
                    (name, description),
                )
                return cursor.rowcount == 1
        except DatabaseError as err:
            print(f"Error in inserting Publisher: {err}")
            return False

    def update_publisher(
        self,
        id: int,
        *,
        name: str | None = None,
        description: str | None = None,
    ) -> bool:
        fields = {"name": name, "description": description}
        updates = {k: v for k, v in fields.items() if v is not None}
        if not updates:
            return False

        set_clause = ", ".join(f"{col} = %s" for col in updates)
        values = list(updates.values()) + [id]
        sql = f"update publisher set {set_clause} where id = %s"

        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute(sql, values)
                return cursor.rowcount == 1
        except DatabaseError as err:
            print(f"Error in updating Publisher: {err}")
            return False

    def remove_publisher(self, id: int) -> bool:
        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute("delete from publisher where id = %s", (id,))
                return cursor.rowcount == 1
        except DatabaseError as err:
            print(f"Error in removing Publisher: {err}")
            return False

    # Studios
    def list_all_studios(self) -> list[DeveloperStudio]:
        result = list[DeveloperStudio]()
        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute("select * from developer_studio")
                result = [
                    s
                    for row in cursor.fetchall()
                    if (s := DeveloperStudio.from_row(row)) is not None
                ]
        except DatabaseError as err:
            print(f"Error with database: {err}")
        return result

    def list_studio_by_id(self, id: int) -> DeveloperStudio | None:
        result: DeveloperStudio | None = None
        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute("select * from developer_studio where id = %s", (id,))
                result = DeveloperStudio.from_row(cursor.fetchone())
        except DatabaseError as err:
            print(f"Error with database: {err}")
        return result

    def insert_studio(
        self, name: str | None = None, description: str | None = None
    ) -> bool:
        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute(
                    "insert into developer_studio (name, description) values (%s, %s)",
                    (name, description),
                )
                return cursor.rowcount == 1
        except DatabaseError as err:
            print(f"Error in inserting Studio: {err}")
            return False

    def update_studio(
        self,
        id: int,
        *,
        name: str | None = None,
        description: str | None = None,
    ) -> bool:
        fields = {"name": name, "description": description}
        updates = {k: v for k, v in fields.items() if v is not None}
        if not updates:
            return False

        set_clause = ", ".join(f"{col} = %s" for col in updates)
        values = list(updates.values()) + [id]
        sql = f"update developer_studio set {set_clause} where id = %s"

        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute(sql, values)
                return cursor.rowcount == 1
        except DatabaseError as err:
            print(f"Error in updating Studio: {err}")
            return False

    def remove_studio(self, id: int) -> bool:
        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute("delete from developer_studio where id = %s", (id,))
                return cursor.rowcount == 1
        except DatabaseError as err:
            print(f"Error in removing Studio: {err}")
            return False

    # Game Art
    def list_game_art(self, game_id: int) -> GameArt | None:
        result: GameArt | None = None
        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute("select * from game_art where game_id = %s", (game_id,))
                result = GameArt.from_row(cursor.fetchone())
        except DatabaseError as err:
            print(f"Error with database: {err}")
        return result

    def upsert_game_art(
        self, game_id: int, header: str, icon: str, capsule: str
    ) -> bool:
        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute(
                    """
                    insert into game_art (game_id, header, icon, capsule)
                    values (%s, %s, %s, %s)
                    on conflict (game_id) do update set
                        header = excluded.header,
                        icon = excluded.icon,
                        capsule = excluded.capsule
                    """,
                    (game_id, header, icon, capsule),
                )
                return cursor.rowcount >= 1
        except DatabaseError as err:
            print(f"Error in upserting GameArt: {err}")
            return False

    def remove_game_art(self, game_id: int) -> bool:
        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute("delete from game_art where game_id = %s", (game_id,))
                return cursor.rowcount == 1
        except DatabaseError as err:
            print(f"Error in removing GameArt: {err}")
            return False

    # Achievements
    def list_achievements_by_game(self, game_id: int) -> list[Achivements]:
        result = list[Achivements]()
        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute(
                    "select * from achievements where game_id = %s", (game_id,)
                )
                result = [
                    a
                    for row in cursor.fetchall()
                    if (a := Achivements.from_row(row)) is not None
                ]
        except DatabaseError as err:
            print(f"Error with database: {err}")
        return result

    def insert_achievement(
        self,
        game_id: int,
        icon: str | None = None,
        description: str | None = None,
    ) -> bool:
        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute(
                    "insert into achievements (game_id, icon, description) values (%s, %s, %s)",
                    (game_id, icon, description),
                )
                return cursor.rowcount == 1
        except DatabaseError as err:
            print(f"Error in inserting Achievement: {err}")
            return False

    def remove_achievement(self, id: int) -> bool:
        try:
            with self.connect() as client, client.cursor() as cursor:
                cursor.execute("delete from achievements where id = %s", (id,))
                return cursor.rowcount == 1
        except DatabaseError as err:
            print(f"Error in removing Achievement: {err}")
            return False
