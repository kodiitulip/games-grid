from games_grid.data_access import GridDataAccess
from games_grid.types import NullType


class TUIGrid:
    def __init__(self) -> None:
        self.access = GridDataAccess()

    def menu(self) -> None:
        while True:
            print("""
╔════════════════════════╗
║ Games Grid           ║
╚════════════════════════╝
1) Jogos
2) Estúdios
3) Publicadoras
q) Sair
""")
            choice = input("Digite uma opção (1..1 / q): ")
            match choice:
                case "1":
                    self.menu_games()
                case "2":
                    self.menu_studio()
                case "3":
                    self.menu_publisher()
                case "q" | "Q":
                    break
                case _:
                    print(f"Opção invalida: {choice}.")

    def menu_games(self) -> None:
        while True:
            print("""
╔════════════════════════╗
║ Cadastro de Jogos      ║
╚════════════════════════╝
1) Listar todos os Jogos
2) Pesquisar jogo por ID
3) Pesquisar jogo por Nome
4) Inserir um jogo
5) Atualizar um jogo
6) Remover um jogo
7) Arte
8) Conquista
q) Voltar
""")
            choice = input("Digite uma opção (1..8 / q): ")
            match choice:
                case "1":
                    self.list_all_games()
                    input("Pressione qualquer coisa para continuar...")
                case "2":
                    self.list_game_by_id()
                    input("Pressione qualquer coisa para continuar...")
                case "3":
                    self.list_game_by_name()
                    input("Pressione qualquer coisa para continuar...")
                case "4":
                    self.insert_game()
                case "5":
                    self.update_game()
                case "6":
                    self.remove_game()
                case "7":
                    self.menu_game_art()
                case "8":
                    self.menu_achievements()
                case "q" | "Q":
                    break
                case _:
                    print(f"Opção invalida: {choice}.")

    def menu_studio(self) -> None:
        while True:
            print("""
╔════════════════════════╗
║ Cadastro de Estúdios   ║
╚════════════════════════╝
1) Listar todos os Estúdios
2) Pesquisar um Estúdio por ID
3) Inserir um Estúdio
4) Atualizar um Estúdio
5) Remover um Estúdio
q) Voltar
""")
            choice = input("Digite uma opção (1..5 / q): ")
            match choice:
                case "1":
                    self.list_all_studios()
                    input("Pressione qualquer coisa para continuar...")
                case "2":
                    self.list_studio_by_id()
                    input("Pressione qualquer coisa para continuar...")
                case "3":
                    self.insert_studio()
                case "4":
                    self.update_studio()
                case "5":
                    self.remove_studio()
                case "q" | "Q":
                    break
                case _:
                    print(f"Opção invalida: {choice}.")

    def menu_publisher(self) -> None:
        while True:
            print("""
╔════════════════════════╗
║ Cadastro de Publicadoras ║
╚════════════════════════╝
1) Listar todas as Publicadoras
2) Pesquisar uma Publicadora por ID
3) Inserir uma Publicadora
4) Atualizar uma Publicadora
5) Remover uma Publicadora
q) Voltar
""")
            choice = input("Digite uma opção (1..5 / q): ")
            match choice:
                case "1":
                    self.list_all_publishers()
                    input("Pressione qualquer coisa para continuar...")
                case "2":
                    self.list_publisher_by_id()
                    input("Pressione qualquer coisa para continuar...")
                case "3":
                    self.insert_publisher()
                case "4":
                    self.update_publisher()
                case "5":
                    self.remove_publisher()
                case "q" | "Q":
                    break
                case _:
                    print(f"Opção invalida: {choice}.")

    def menu_game_art(self) -> None:
        while True:
            print("""
╔════════════════════════╗
║ Arte do Jogo           ║
╚════════════════════════╝
1) Ver arte de um jogo
2) Inserir/Atualizar arte
3) Remover arte
q) Voltar
""")
            choice = input("Digite uma opção (1..3 / q): ")
            match choice:
                case "1":
                    self.show_game_art()
                    input("Pressione qualquer coisa para continuar...")
                case "2":
                    self.upsert_game_art()
                case "3":
                    self.remove_game_art()
                case "q" | "Q":
                    break
                case _:
                    print(f"Opção invalida: {choice}.")

    def menu_achievements(self) -> None:
        while True:
            print("""
╔════════════════════════╗
║ Conquistas             ║
╚════════════════════════╝
1) Listar conquistas de um jogo
2) Inserir conquista
3) Remover conquista
q) Voltar
""")
            choice = input("Digite uma opção (1..3 / q): ")
            match choice:
                case "1":
                    self.list_achievements()
                    input("Pressione qualquer coisa para continuar...")
                case "2":
                    self.insert_achievement()
                case "3":
                    self.remove_achievement()
                case "q" | "Q":
                    break
                case _:
                    print(f"Opção invalida: {choice}.")

    # Game actions
    def list_all_games(self) -> None:
        games = self.access.list_all_games()
        if len(games) <= 0:
            return print("Nenhum Jogo encontrado")
        for g in games:
            print(g)

    def list_game_by_id(self) -> None:
        try:
            id = int(input("ID para pesquisar: "))
            game = self.access.list_games_by_id(id)
            print(game if game else "Nenhum Jogo encontrado.")
        except ValueError as err:
            print(f"ID inválido: {err}")

    def list_game_by_name(self) -> None:
        name = "%" + input("Nome para pesquisar: ") + "%"
        game = self.access.list_games_by_name(name)
        print(game if game else "Nenhum Jogo encontrado.")

    def insert_game(self) -> None:
        try:
            name = input("Nome do Jogo: ")
            desc = input("Descrição do Jogo: ")
            std = int(input("ID do Estúdio do Jogo: "))
            pubb = input("ID da Publicadora do Jogo (deixe vazio para NULL): ")
            pub = int(pubb) if len(pubb) > 0 else None

            ok = self.access.insert_game(
                name=name, description=desc, studio_id=std, publisher_id=pub
            )
            print("Jogo inserido." if ok else "Falha ao inserir jogo.")
        except ValueError as err:
            print(f"ID inválido: {err}")

    def update_game(self) -> None:
        try:
            id = int(input("ID do Jogo: "))
            name = input("Nome do Jogo (deixe vazio para não mudar): ") or None
            desc = input("Descrição do Jogo (deixe vazio para não mudar): ") or None
            stdd = input("ID do Estúdio do Jogo (deixe vazio para não mudar): ") or None
            stdd = int(stdd) if stdd else None
            pubb = (
                input(
                    "ID da Publicadora do Jogo (deixe vazio para não mudar, NULL para remover): "
                )
                or None
            )
            pubb = (
                NullType
                if pubb and pubb.upper() == "NULL"
                else int(pubb)
                if pubb
                else None
            )

            ok = self.access.update_game(
                id,
                name=name,
                description=desc,
                studio_id=stdd,
                publisher_id=pubb,
            )
            print("Jogo atualizado." if ok else "Nenhuma alteração feita.")
        except ValueError as err:
            print(f"ID inválido: {err}")

    def remove_game(self) -> None:
        try:
            id = int(input("ID do Jogo: "))
            ok = self.access.remove_game(id)
            print("Jogo removido." if ok else "Nenhum Jogo encontrado.")
        except ValueError as err:
            print(f"ID inválido: {err}")

    # Studio actions
    def list_all_studios(self) -> None:
        studios = self.access.list_all_studios()
        if len(studios) <= 0:
            return print("Nenhum Estúdio encontrado")
        for s in studios:
            print(s)

    def list_studio_by_id(self) -> None:
        try:
            id = int(input("ID para pesquisar: "))
            studio = self.access.list_studio_by_id(id)
            print(studio if studio else "Nenhum Estúdio encontrado.")
        except ValueError as err:
            print(f"ID inválido: {err}")

    def insert_studio(self) -> None:
        name = input("Nome do Estúdio: ")
        desc = input("Descrição do Estúdio: ")
        ok = self.access.insert_studio(name=name, description=desc)
        print("Estúdio inserido." if ok else "Falha ao inserir estúdio.")

    def update_studio(self) -> None:
        try:
            id = int(input("ID do Estúdio: "))
            name = input("Nome do Estúdio (deixe vazio para não mudar): ") or None
            desc = input("Descrição do Estúdio (deixe vazio para não mudar): ") or None

            ok = self.access.update_studio(id, name=name, description=desc)
            print("Estúdio atualizado." if ok else "Nenhuma alteração feita.")
        except ValueError as err:
            print(f"ID inválido: {err}")

    def remove_studio(self) -> None:
        try:
            id = int(input("ID do Estúdio: "))
            ok = self.access.remove_studio(id)
            print("Estúdio removido." if ok else "Nenhum Estúdio encontrado.")
        except ValueError as err:
            print(f"ID inválido: {err}")

    # Publisher actions
    def list_all_publishers(self) -> None:
        publishers = self.access.list_all_publishers()
        if len(publishers) <= 0:
            return print("Nenhuma Publicadora encontrada")
        for p in publishers:
            print(p)

    def list_publisher_by_id(self) -> None:
        try:
            id = int(input("ID para pesquisar: "))
            publisher = self.access.list_publisher_by_id(id)
            print(publisher if publisher else "Nenhuma Publicadora encontrada.")
        except ValueError as err:
            print(f"ID inválido: {err}")

    def insert_publisher(self) -> None:
        name = input("Nome da Publicadora: ")
        desc = input("Descrição da Publicadora: ")
        ok = self.access.insert_publisher(name=name, description=desc)
        print("Publicadora inserida." if ok else "Falha ao inserir publicadora.")

    def update_publisher(self) -> None:
        try:
            id = int(input("ID da Publicadora: "))
            name = input("Nome da Publicadora (deixe vazio para não mudar): ") or None
            desc = (
                input("Descrição da Publicadora (deixe vazio para não mudar): ") or None
            )

            ok = self.access.update_publisher(id, name=name, description=desc)
            print("Publicadora atualizada." if ok else "Nenhuma alteração feita.")
        except ValueError as err:
            print(f"ID inválido: {err}")

    def remove_publisher(self) -> None:
        try:
            id = int(input("ID da Publicadora: "))
            ok = self.access.remove_publisher(id)
            print("Publicadora removida." if ok else "Nenhuma Publicadora encontrada.")
        except ValueError as err:
            print(f"ID inválido: {err}")

    # Game art actions
    def show_game_art(self) -> None:
        try:
            game_id = int(input("ID do Jogo: "))
            art = self.access.list_game_art(game_id)
            print(art if art else "Nenhuma arte encontrada para esse jogo.")
        except ValueError as err:
            print(f"ID inválido: {err}")

    def upsert_game_art(self) -> None:
        try:
            game_id = int(input("ID do Jogo: "))
            header = input("URL do header: ")
            icon = input("URL do ícone: ")
            capsule = input("URL da capsule: ")
            ok = self.access.upsert_game_art(game_id, header, icon, capsule)
            print("Arte salva." if ok else "Falha ao salvar arte.")
        except ValueError as err:
            print(f"ID inválido: {err}")

    def remove_game_art(self) -> None:
        try:
            game_id = int(input("ID do Jogo: "))
            ok = self.access.remove_game_art(game_id)
            print("Arte removida." if ok else "Nenhuma arte encontrada.")
        except ValueError as err:
            print(f"ID inválido: {err}")

    # Achievement actions
    def list_achievements(self) -> None:
        try:
            game_id = int(input("ID do Jogo: "))
            achievements = self.access.list_achievements_by_game(game_id)
            if len(achievements) <= 0:
                return print("Nenhuma conquista encontrada.")
            for a in achievements:
                print(a)
        except ValueError as err:
            print(f"ID inválido: {err}")

    def insert_achievement(self) -> None:
        try:
            game_id = int(input("ID do Jogo: "))
            icon = input("URL do ícone (deixe vazio para NULL): ") or None
            desc = input("Descrição (deixe vazio para NULL): ") or None
            ok = self.access.insert_achievement(game_id, icon=icon, description=desc)
            print("Conquista inserida." if ok else "Falha ao inserir conquista.")
        except ValueError as err:
            print(f"ID inválido: {err}")

    def remove_achievement(self) -> None:
        try:
            id = int(input("ID da Conquista: "))
            ok = self.access.remove_achievement(id)
            print("Conquista removida." if ok else "Nenhuma conquista encontrada.")
        except ValueError as err:
            print(f"ID inválido: {err}")


def main() -> None:
    tui = TUIGrid()
    tui.menu()


if __name__ == "__main__":
    main()
